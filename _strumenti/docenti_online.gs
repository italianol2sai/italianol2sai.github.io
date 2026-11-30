/**
 * Salvataggio online dell'Area docenti (italianol2sai.github.io/docenti/), gratis, con un Foglio Google.
 * 2026-11-30, Erila: «bisogna salvare ogni classe per il docente».
 *
 * COME SI ATTIVA (una volta sola, dall'account Google di Erila):
 *  1. Apri https://sheets.new e chiama il foglio «Area docenti - dati».
 *  2. Menu Estensioni → Apps Script. Cancella quello che c'è e incolla TUTTO questo file. Metti al posto di CHIAVE
 *     il valore che ti dà Claude (è un'impronta della password: la password non c'è). Salva (icona del dischetto).
 *  3. In alto a destra: Esegui il deployment → Nuovo deployment → ingranaggio → «App web».
 *     Esegui come: «Me». Chi ha accesso: «Chiunque». → Esegui il deployment → Autorizza l'accesso (scegli il tuo account,
 *     «Avanzate» → «Vai a … (non sicuro)» → Consenti).
 *  4. Copia l'«URL dell'app web» (finisce con /exec) e mandalo a Claude: lo mette in docenti/online.js.
 *
 * Nel foglio ogni riga è una classe: id | ultimo salvataggio | nome della classe | dati CIFRATI con la password dei docenti.
 * Chi non ha la password non può né leggere né scrivere. Non modificare il foglio a mano.
 */
const CHIAVE = 'METTI_QUI_LA_CHIAVE';
const FOGLIO = 'classi';
const PEZZO = 45000; // una cella tiene al massimo 50.000 caratteri

function foglio_() {
  const ss = SpreadsheetApp.getActiveSpreadsheet();
  return ss.getSheetByName(FOGLIO) || ss.insertSheet(FOGLIO);
}
function risposta_(o) {
  return ContentService.createTextOutput(JSON.stringify(o)).setMimeType(ContentService.MimeType.JSON);
}
function doGet(e) {
  if (!e || !e.parameter || e.parameter.chiave !== CHIAVE) return risposta_({ errore: 'chiave' });
  const righe = foglio_().getDataRange().getValues();
  const classi = righe.filter(r => r[0]).map(r => ({ id: String(r[0]), salvato: r[1], dati: r.slice(3).join('') }));
  return risposta_({ classi: classi });
}
function doPost(e) {
  let b;
  try { b = JSON.parse(e.postData.contents); } catch (x) { return risposta_({ errore: 'dati' }); }
  if (b.chiave !== CHIAVE) return risposta_({ errore: 'chiave' });
  if (!b.id || typeof b.dati !== 'string') return risposta_({ errore: 'dati' });
  const lock = LockService.getScriptLock();
  lock.waitLock(20000);
  try {
    const s = foglio_();
    const ids = s.getLastRow() ? s.getRange(1, 1, s.getLastRow(), 1).getValues().map(r => String(r[0])) : [];
    if (String(b.id).indexOf('_x_') === 0) { // classe eliminata: tolgo la sua riga
      const i = ids.indexOf(String(b.id).slice(3));
      if (i >= 0) { s.deleteRow(i + 1); ids.splice(i, 1); }
    }
    const pezzi = b.dati.match(new RegExp('[\\s\\S]{1,' + PEZZO + '}', 'g')) || [''];
    const riga = [String(b.id), new Date(), String(b.nome || '')].concat(pezzi);
    let n = ids.indexOf(String(b.id)) + 1;
    if (n <= 0) n = s.getLastRow() + 1;
    if (s.getMaxColumns() < riga.length) s.insertColumnsAfter(s.getMaxColumns(), riga.length - s.getMaxColumns());
    s.getRange(n, 1, 1, s.getMaxColumns()).clearContent();
    s.getRange(n, 1, 1, riga.length).setNumberFormat('@').setValues([riga]);
    return risposta_({ ok: true });
  } finally {
    lock.releaseLock();
  }
}
