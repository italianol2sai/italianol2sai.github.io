/* Unione delle modifiche di più docenti (2026-12-09, pezzo 1 «sicurezza dei dati», approvato da Erila).
   Prima il Foglio salvava la classe INTERA: se due docenti lavoravano sulla stessa classe, l'ultimo cancellava
   le modifiche dell'altro. Ora ogni dispositivo ricorda l'ultima versione scaricata (la «base») e, se nel frattempo
   qualcun altro ha salvato, unisce le due versioni elemento per elemento (obiettivi e attività hanno già un id):
   - cambiato solo da me → tengo il mio; cambiato solo dall'altro → tengo il suo;
   - cambiato da entrambi lo stesso campo → vince chi sta salvando adesso (caso rarissimo);
   - aggiunto da uno dei due → resta; tolto da uno dei due e non toccato dall'altro → va via.
   unisci(base, mio, loro) → versione unita. Funziona anche in Node (per i test). */
(function (root) {
  const tipo = x => Array.isArray(x) ? "lista" : (x && typeof x === "object") ? "oggetto" : "valore";
  function uguali(a, b) {
    if (a === b) return true;
    const ta = tipo(a); if (ta !== tipo(b) || ta === "valore") return a === b || (a == null && b == null);
    if (ta === "lista") return a.length === b.length && a.every((x, i) => uguali(x, b[i]));
    const ka = Object.keys(a).filter(k => a[k] !== undefined), kb = Object.keys(b).filter(k => b[k] !== undefined);
    return ka.length === kb.length && ka.every(k => Object.prototype.hasOwnProperty.call(b, k) && uguali(a[k], b[k]));
  }
  const copia = x => x === undefined ? undefined : JSON.parse(JSON.stringify(x));
  const conId = l => Array.isArray(l) && l.length > 0 && l.every(x => x && typeof x === "object" && !Array.isArray(x) && x.id != null);
  const semplici = l => Array.isArray(l) && l.every(x => tipo(x) === "valore");

  function unisci(base, mio, loro) {
    if (uguali(mio, loro)) return copia(mio);
    if (base !== undefined && uguali(mio, base)) return copia(loro);
    if (base !== undefined && uguali(loro, base)) return copia(mio);
    if (mio === undefined) return copia(loro);
    if (loro === undefined) return copia(mio);
    const tm = tipo(mio), tl = tipo(loro);
    if (tm === "lista" && tl === "lista") {
      const b = Array.isArray(base) ? base : [];
      if ((conId(mio) || !mio.length) && (conId(loro) || !loro.length) && (conId(b) || !b.length) && (mio.length || loro.length)) return listaConId(b, mio, loro);
      if (semplici(mio) && semplici(loro) && semplici(b)) return insieme(b, mio, loro);
      return copia(mio);                       // liste senza id (es. righe del sillabo): vince chi salva
    }
    if (tm === "oggetto" && tl === "oggetto") return oggetto(tipo(base) === "oggetto" ? base : undefined, mio, loro);
    return copia(mio);                         // stesso valore cambiato da entrambi: vince chi salva
  }
  function oggetto(base, mio, loro) {
    const out = {};
    const chiavi = [...new Set([...Object.keys(loro), ...Object.keys(mio)])];
    for (const k of chiavi) {
      const b = base ? base[k] : undefined, m = mio[k], l = loro[k];
      const inM = Object.prototype.hasOwnProperty.call(mio, k), inL = Object.prototype.hasOwnProperty.call(loro, k), inB = !!base && Object.prototype.hasOwnProperty.call(base, k);
      if (k === "_agg") { out[k] = String(m || "") > String(l || "") ? m : l; continue; }
      if (inM && inL) { out[k] = unisci(b, m, l); continue; }
      if (inM && !inL) { if (inB && uguali(m, b)) continue; out[k] = copia(m); continue; }   // tolto da loro
      if (inL && !inM) { if (inB && uguali(l, b)) continue; out[k] = copia(l); }             // tolto da me
    }
    return out;
  }
  function insieme(base, mio, loro) {
    const tolti = new Set([...base.filter(x => !mio.includes(x)), ...base.filter(x => !loro.includes(x))]);
    const out = [];
    for (const x of [...loro, ...mio]) if (!tolti.has(x) && !out.includes(x)) out.push(x);
    return out;
  }
  function listaConId(base, mio, loro) {
    const B = new Map(base.map(x => [String(x.id), x])), M = new Map(mio.map(x => [String(x.id), x])), L = new Map(loro.map(x => [String(x.id), x]));
    const tieni = new Map();
    for (const id of new Set([...L.keys(), ...M.keys()])) {
      const b = B.get(id), m = M.get(id), l = L.get(id);
      if (m && l) tieni.set(id, unisci(b, m, l));
      else if (m) { if (!(b && uguali(m, b))) tieni.set(id, copia(m)); }   // se c'era e l'altro l'ha tolto senza che io lo cambiassi: via
      else if (l) { if (!(b && uguali(l, b))) tieni.set(id, copia(l)); }
    }
    // ordine: quello di chi ha riordinato; se nessuno o entrambi, quello dell'altro docente
    const ordine = l => l.map(x => String(x.id)).filter(id => B.has(id) && tieni.has(id));
    const ob = ordine(base), om = ordine(mio), ol = ordine(loro);
    const primo = (!uguali(om, ob) && uguali(ol, ob)) ? mio : loro, secondo = primo === mio ? loro : mio;
    const out = [], visti = new Set();
    primo.forEach(x => { const id = String(x.id); if (tieni.has(id) && !visti.has(id)) { out.push(tieni.get(id)); visti.add(id); } });
    // elementi nuovi dell'altra lista: subito prima dell'elemento che li segue nella loro lista (in fondo se erano gli ultimi)
    secondo.forEach((x, i) => {
      const id = String(x.id); if (!tieni.has(id) || visti.has(id)) return;
      let pos = out.length;
      for (let j = i + 1; j < secondo.length; j++) { const p = out.findIndex(y => String(y.id) === String(secondo[j].id)); if (p >= 0) { pos = p; break; } }
      out.splice(pos, 0, tieni.get(id)); visti.add(id);
    });
    return out;
  }
  root.unisciVersioni = unisci;
  root.ugualiVersioni = uguali;
})(typeof window !== "undefined" ? window : globalThis);
