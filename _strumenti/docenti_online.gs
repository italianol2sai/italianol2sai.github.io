const CHIAVE = 'METTI_QUI_LA_CHIAVE';  // ← NON CAMBIARE: nel Foglio di Erila qui c'è già la chiave giusta
// ======== AGGIORNANDO IL CODICE: lascia la riga qui sopra com'è e sostituisci tutto quello che c'è SOTTO questa riga ========

/**
 * Salvataggio online dell'Area docenti (italianol2sai.github.io/docenti/), gratis, con un Foglio Google.
 * 2026-11-30, Erila: «bisogna salvare ogni classe per il docente».
 * 2026-12-09 (versione 2, pezzo 1 «sicurezza dei dati»):
 *  - niente più sovrascritture tra docenti: ogni salvataggio dice da quale versione parte; se nel frattempo un altro
 *    docente ha salvato, il Foglio risponde «conflitto» e la pagina unisce le due versioni prima di riprovare;
 *  - CESTINO: una classe eliminata finisce nel foglio «cestino» (si può recuperare), non viene più cancellata;
 *  - BACKUP: ogni giorno, al primo salvataggio, si crea una copia «backup-AAAA-MM-GG» del foglio delle classi
 *    (restano le ultime 30).
 *
 * PRIMA ATTIVAZIONE (una volta sola, dall'account Google di Erila):
 *  1. Apri https://sheets.new e chiama il foglio «Area docenti - dati».
 *  2. Menu Estensioni → Apps Script. Incolla TUTTO questo file e metti al posto di METTI_QUI_LA_CHIAVE il valore che
 *     ti dà Claude (è un'impronta della password: la password non c'è). Salva.
 *  3. Esegui il deployment → Nuovo deployment → «App web». Esegui come: «Me». Chi ha accesso: «Chiunque».
 *  4. Copia l'«URL dell'app web» (finisce con /exec) e mandalo a Claude: lo mette in docenti/online.js.
 *
 * AGGIORNAMENTO (quando Claude cambia questo file): Estensioni → Apps Script, sostituisci tutto SOTTO la prima riga,
 * salva, poi Esegui il deployment → Gestisci deployment → matita ✏️ → Versione: «Nuova versione» → Esegui il deployment.
 * L'indirizzo /exec resta lo stesso.
 *
 * RECUPERARE UNA CLASSE O UN BACKUP: scrivi a Claude; oppure copia a mano la riga dal foglio «cestino» o «backup-…»
 * nel foglio «classi» (le colonne sono le stesse dalla prima in poi, il cestino ha in più la data in fondo).
 *
 * Nel foglio ogni riga è una classe: id | ultimo salvataggio | nome della classe | dati CIFRATI con la password dei docenti.
 * Chi non ha la password non può né leggere né scrivere. Non modificare il foglio «classi» a mano.
 */
const FOGLIO = 'classi';
const CESTINO = 'cestino';
const BACKUP_DA_TENERE = 30;
const PEZZO = 45000; // una cella tiene al massimo 50.000 caratteri

function foglio_(nome) {
  const ss = SpreadsheetApp.getActiveSpreadsheet();
  return ss.getSheetByName(nome || FOGLIO) || ss.insertSheet(nome || FOGLIO);
}
function risposta_(o) {
  return ContentService.createTextOutput(JSON.stringify(o)).setMimeType(ContentService.MimeType.JSON);
}
function versione_(v) { return v instanceof Date ? v.toISOString() : String(v == null ? '' : v); }
function riga_(r) { return { id: String(r[0]), salvato: versione_(r[1]), dati: r.slice(3).join('') }; }

function doGet(e) {
  if (!e || !e.parameter || e.parameter.chiave !== CHIAVE) return risposta_({ errore: 'chiave' });
  const righe = foglio_().getDataRange().getValues();
  return risposta_({ classi: righe.filter(r => r[0]).map(riga_), versione: 2 });
}

/* backup del giorno: copia del foglio «classi» prima del primo salvataggio della giornata */
function backupOggi_() {
  const ss = SpreadsheetApp.getActiveSpreadsheet();
  const nome = 'backup-' + Utilities.formatDate(new Date(), Session.getScriptTimeZone() || 'Europe/Rome', 'yyyy-MM-dd');
  if (ss.getSheetByName(nome)) return;
  const s = foglio_();
  if (!s.getLastRow()) return;
  s.copyTo(ss).setName(nome);
  const vecchi = ss.getSheets().map(x => x.getName()).filter(n => /^backup-\d{4}-\d{2}-\d{2}$/.test(n)).sort();
  while (vecchi.length > BACKUP_DA_TENERE) ss.deleteSheet(ss.getSheetByName(vecchi.shift()));
}

function doPost(e) {
  let b;
  try { b = JSON.parse(e.postData.contents); } catch (x) { return risposta_({ errore: 'dati' }); }
  if (b.chiave !== CHIAVE) return risposta_({ errore: 'chiave' });
  if (!b.id || typeof b.dati !== 'string') return risposta_({ errore: 'dati' });
  const lock = LockService.getScriptLock();
  lock.waitLock(20000);
  try {
    try { backupOggi_(); } catch (x) { console.log('backup non riuscito', x); }
    const s = foglio_();
    const id = String(b.id);
    const tutte = s.getLastRow() ? s.getRange(1, 1, s.getLastRow(), Math.max(3, s.getLastColumn())).getValues() : [];
    const ids = tutte.map(r => String(r[0]));
    if (id.indexOf('_x_') === 0) { // classe eliminata: la sua riga va nel CESTINO, non si perde
      const i = ids.indexOf(id.slice(3));
      if (i >= 0) {
        const c = foglio_(CESTINO), r = tutte[i].slice();
        while (r.length && r[r.length - 1] === '') r.pop();
        r.push(new Date());
        if (c.getMaxColumns() < r.length) c.insertColumnsAfter(c.getMaxColumns(), r.length - c.getMaxColumns());
        c.getRange(c.getLastRow() + 1, 1, 1, r.length).setNumberFormat('@').setValues([r.map(String)]);
        s.deleteRow(i + 1); ids.splice(i, 1); tutte.splice(i, 1);
      }
    }
    let n = ids.indexOf(id) + 1;
    // controllo della versione: se la pagina dice da quale versione parte e nel frattempo qualcuno ha salvato,
    // non sovrascrivo: rimando la versione attuale, la pagina unisce e riprova. (Le pagine vecchie non mandano «base».)
    if (typeof b.base === 'string' && n > 0 && versione_(tutte[n - 1][1]) !== b.base) {
      return risposta_(Object.assign({ errore: 'conflitto' }, riga_(tutte[n - 1])));
    }
    const pezzi = b.dati.match(new RegExp('[\\s\\S]{1,' + PEZZO + '}', 'g')) || [''];
    const ora = new Date().toISOString();
    const riga = [id, ora, String(b.nome || '')].concat(pezzi);
    if (n <= 0) n = s.getLastRow() + 1;
    if (s.getMaxColumns() < riga.length) s.insertColumnsAfter(s.getMaxColumns(), riga.length - s.getMaxColumns());
    s.getRange(n, 1, 1, s.getMaxColumns()).clearContent();
    s.getRange(n, 1, 1, riga.length).setNumberFormat('@').setValues([riga]);
    return risposta_({ ok: true, salvato: ora });
  } finally {
    lock.releaseLock();
  }
}
