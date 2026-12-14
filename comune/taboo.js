/* Gioco di classe «Taboo al contrario» (Erila, 2026-11-30).
   Ogni carta ha un argomento: la squadra (o la coppia) dice parole sull'argomento e prende 1 punto per ogni
   parola che è sulla carta (8 parole nascoste). Si gioca alla LIM (chi controlla scrive la parola detta) oppure
   con il telefono di chi controlla (vede le parole e le tocca). Pulsante per stampare le carte da ritagliare.
   Dati in window.TABOO (generati da _strumenti/taboo.py). */
(function(){
const D = window.TABOO, UP = !!D.maiuscolo;
const app = document.getElementById("app");
const T = s => UP ? s.toUpperCase() : s;
const el = (tag, attr, ...figli) => { const e = document.createElement(tag);
  for (const k in (attr || {})) { if (k === "on") for (const ev in attr.on) e.addEventListener(ev, attr.on[ev]); else if (k === "html") e.innerHTML = attr[k]; else e.setAttribute(k, attr[k]); }
  figli.flat().forEach(f => e.append(f && f.nodeType ? f : document.createTextNode(f == null ? "" : f))); return e; };

/* --- confronto delle parole: maiuscole, accenti, articoli, spazi, plurali e un errore di battitura --- */
const VUOTE = new Set(["il","lo","la","l","i","gli","le","un","uno","una","mi","ti","si","ci","un'"]);
function pulisci(s){
  return s.toLowerCase().normalize("NFD").replace(/[̀-ͯ]/g, "").replace(/[’`]/g, "'")
    .replace(/[^a-z0-9' -]/g, " ").replace(/'/g, "' ").split(/[\s-]+/).map(w => w.replace(/'$/, ""))
    .filter((w, i, a) => w && !(VUOTE.has(w) && a.length > 1 && i === 0));
}
const radice = w => w.length > 3 ? w.replace(/[aeiou]$/, "") : w;
const forma = s => pulisci(s).map(radice).join(" ");
function lev(a, b){ if (Math.abs(a.length - b.length) > 1) return 2;
  const m = []; for (let i = 0; i <= a.length; i++){ m[i] = [i]; for (let j = 1; j <= b.length; j++) m[i][j] = i ? Math.min(m[i-1][j] + 1, m[i][j-1] + 1, m[i-1][j-1] + (a[i-1] === b[j-1] ? 0 : 1)) : j; }
  return m[a.length][b.length]; }
function uguale(detta, parola){
  const g = forma(detta); if (!g) return false;
  return parola.split("|").some(v => { const f = forma(v); return f === g || (f.length >= 5 && lev(f, g) <= 1); });
}
const mostra = p => T(p.split("|")[0]);

/* --- impostazioni (si ricordano sul dispositivo) --- */
const KEY = "taboo-" + D.livello;
let S = { modo: "squadre", n: 2, nomi: [], tempo: 90, giri: 2, da: 1, a: D.unita.length, vedo: false };
try { Object.assign(S, JSON.parse(localStorage.getItem(KEY) || "{}")); } catch(e){}
// link diretto a un'unità (es. taboo/alfa.html?u=11, dalla ricerca del sito): si parte da quell'unità (2026-12-14)
try { const qu = parseInt(new URLSearchParams(location.search).get("u"), 10); if (qu >= 1 && qu <= D.unita.length) { S.da = qu; S.a = qu; } } catch(e){}
const salva = () => { try { localStorage.setItem(KEY, JSON.stringify(S)); } catch(e){} };
const nomeDefault = i => T((S.modo === "coppie" ? "Coppia " : "Squadra ") + (i + 1));
const carteScelte = () => D.carte.filter(c => c.u >= S.da && c.u <= S.a);

/* --- schermata iniziale --- */
function inizio(){
  app.innerHTML = "";
  app.append(
    el("a", { class: "t-back", href: D.indietro }, T("← Tutti i materiali")),
    el("h1", {}, T("🗣️ Taboo al contrario")),
    el("p", { class: "t-sub" }, T(D.libro + " · gioco di classe con " + D.carte.length + " carte")),
    el("div", { class: "t-regole" },
      el("strong", {}, T("Come si gioca")),
      el("ol", {},
        el("li", {}, T("Ogni carta ha un argomento e 8 parole nascoste.")),
        el("li", {}, T("La squadra (o la coppia) dice tante parole sull'argomento, prima che finisca il tempo.")),
        el("li", {}, T("Chi controlla scrive la parola detta (alla LIM) oppure la tocca sul telefono.")),
        el("li", {}, T("1 punto per ogni parola che è sulla carta. Vince chi ha più punti.")))));

  const box = el("div", { class: "t-box" });
  // squadre o coppie
  const modo = el("div", { class: "t-scelta" });
  [["squadre", "👥 Squadre"], ["coppie", "🧑‍🤝‍🧑 Coppie"]].forEach(([v, n]) => modo.append(
    el("button", { type: "button", class: "t-opz" + (S.modo === v ? " on" : ""), on: { click(){ S.modo = v; S.nomi = []; salva(); inizio(); } } }, T(n))));
  box.append(el("label", { class: "t-lab" }, T("Come giocate?")), modo);
  // quante
  const nsel = el("div", { class: "t-scelta" });
  [2, 3, 4, 5, 6].forEach(k => nsel.append(el("button", { type: "button", class: "t-opz" + (S.n === k ? " on" : ""), on: { click(){ S.n = k; salva(); inizio(); } } }, String(k))));
  box.append(el("label", { class: "t-lab" }, T(S.modo === "coppie" ? "Quante coppie?" : "Quante squadre?")), nsel);
  // nomi
  const nomi = el("div", { class: "t-nomi" });
  for (let i = 0; i < S.n; i++){
    const inp = el("input", { type: "text", value: S.nomi[i] || "", placeholder: nomeDefault(i), maxlength: "24", "aria-label": nomeDefault(i) });
    inp.addEventListener("input", () => { S.nomi[i] = inp.value; salva(); });
    nomi.append(inp);
  }
  box.append(el("label", { class: "t-lab" }, T("Nomi (se volete)")), nomi);
  // tempo
  const tsel = el("div", { class: "t-scelta" });
  [[60, "1 min"], [90, "1 min e 30"], [120, "2 min"], [0, "Senza tempo"]].forEach(([v, n]) => tsel.append(
    el("button", { type: "button", class: "t-opz" + (S.tempo === v ? " on" : ""), on: { click(){ S.tempo = v; salva(); inizio(); } } }, T(n))));
  box.append(el("label", { class: "t-lab" }, T("Tempo per ogni carta")), tsel);
  // giri
  const gsel = el("div", { class: "t-scelta" });
  [1, 2, 3, 4, 5].forEach(k => gsel.append(el("button", { type: "button", class: "t-opz" + (S.giri === k ? " on" : ""), on: { click(){ S.giri = k; salva(); inizio(); } } }, String(k))));
  box.append(el("label", { class: "t-lab" }, T(S.modo === "coppie" ? "Quante carte per ogni coppia?" : "Quante carte per ogni squadra?")), gsel);
  // unità
  const opzU = sel => D.unita.map((n, i) => el("option", Object.assign({ value: i + 1 }, sel === i + 1 ? { selected: "" } : {}), T((i + 1) + " · " + n)));
  const da = el("select", {}, opzU(S.da)), a = el("select", {}, opzU(S.a));
  const nCarte = el("span", { class: "t-ncarte" });
  const agg = () => { S.da = Math.min(+da.value, +a.value); S.a = Math.max(+da.value, +a.value); salva(); nCarte.textContent = T(carteScelte().length + " carte"); };
  da.onchange = a.onchange = agg;
  box.append(el("label", { class: "t-lab" }, T("Quali unità?")), el("div", { class: "t-unita" }, T("dalla "), da, T(" alla "), a, nCarte));
  agg();
  // chi controlla
  const vedo = el("input", { type: "checkbox", id: "t-vedo" }); vedo.checked = S.vedo;
  vedo.onchange = () => { S.vedo = vedo.checked; salva(); };
  box.append(el("label", { class: "t-check", for: "t-vedo" }, vedo,
    el("span", {}, T("Chi controlla vede le parole e le tocca (telefono dell'insegnante o della coppia). Senza segno: le parole restano nascoste e si scrivono (LIM)."))));

  box.append(el("div", { class: "t-azioni" },
    el("button", { type: "button", class: "t-btn", on: { click: parti } }, T("▶ Inizia il gioco")),
    el("button", { type: "button", class: "t-btn t-btn2", on: { click: stampa } }, T("🖨️ Stampa le carte"))));
  app.append(box);
}

/* --- partita --- */
let G;
function mescola(a){ a = a.slice(); for (let i = a.length - 1; i > 0; i--){ const j = Math.floor(Math.random() * (i + 1)); [a[i], a[j]] = [a[j], a[i]]; } return a; }
function parti(){
  const mazzo = mescola(carteScelte());
  G = { squadre: Array.from({ length: S.n }, (_, i) => ({ nome: (S.nomi[i] || "").trim() ? T(S.nomi[i].trim()) : nomeDefault(i), punti: 0, carte: [] })),
        mazzo, turno: 0, totale: S.n * S.giri };
  annuncio();
}
const chi = () => G.squadre[G.turno % G.squadre.length];
function classifica(){
  return el("div", { class: "t-punti" }, G.squadre.map(s => el("span", { class: s === chi() && G.turno < G.totale ? "on" : "" }, s.nome + ": ", el("b", {}, String(s.punti)))));
}
function annuncio(){
  if (G.turno >= G.totale) return fine();
  app.innerHTML = "";
  app.append(el("p", { class: "t-giro" }, T("Carta " + (G.turno + 1) + " di " + G.totale)), classifica(),
    el("div", { class: "t-tocca" }, el("small", {}, T("Tocca a")), el("strong", {}, chi().nome)),
    el("p", { class: "t-info" }, T(S.vedo ? "Date il telefono a chi controlla. Pronti?" : "Pronti? Quando toccate VIA, parte il tempo.")),
    el("div", { class: "t-azioni" }, el("button", { type: "button", class: "t-btn", on: { click: gioca } }, T("▶ Via!"))));
}
let timer = null;
function gioca(){
  if (!G.mazzo.length) G.mazzo = mescola(carteScelte());
  const c = G.mazzo.pop(), trovate = new Set(); let extra = 0, finito = false;
  app.innerHTML = "";
  const tempoBar = el("div", { class: "t-tempo" }, el("span")), sec = el("span", { class: "t-sec" });
  const punti = el("b", { class: "t-ora" }, "0");
  const fb = el("p", { class: "t-fb", "aria-live": "polite" });
  const caselle = c.p.map((p, i) => {
    const b = el("button", { type: "button", class: "t-casella" + (S.vedo ? " vedo" : "") }, S.vedo ? mostra(p) : String(i + 1));
    if (S.vedo) b.onclick = () => { if (finito) return; if (trovate.has(i)) { trovate.delete(i); b.classList.remove("ok"); } else { trovate.add(i); b.classList.add("ok"); } conta(); };
    else b.disabled = true;
    return b; });
  const conta = () => { punti.textContent = String(trovate.size + extra); if (trovate.size === 8) { fb.className = "t-fb ok"; fb.textContent = T("Bravissimi! Tutte e 8!"); chiudi(); } };
  const carta = el("div", { class: "t-carta" },
    el("img", { src: c.img, alt: "", loading: "eager" }),
    el("div", { class: "t-carta-testo" }, el("small", {}, T((D.voce || "Unità") + " " + c.u + " · " + D.unita[c.u - 1])), el("h2", {}, T(c.t)),
      el("p", {}, T("Dite 8 parole su questo argomento!"))));
  app.append(el("div", { class: "t-riga" }, el("span", { class: "t-chi" }, chi().nome), el("span", {}, T("Punti: "), punti), sec), tempoBar, carta,
    el("div", { class: "t-caselle" }, caselle));
  if (!S.vedo){
    const inp = el("input", { type: "text", class: "t-input", placeholder: T("Scrivi la parola detta…"), autocomplete: "off", autocapitalize: UP ? "characters" : "off", spellcheck: "false" });
    const prova = () => { const v = inp.value.trim(); if (!v || finito) return;
      const i = c.p.findIndex(p => uguale(v, p));
      if (i < 0){ fb.className = "t-fb no"; fb.textContent = T("«" + v + "»: non è sulla carta."); }
      else if (trovate.has(i)){ fb.className = "t-fb"; fb.textContent = T("«" + mostra(c.p[i]) + "» l'avete già detta."); }
      else { trovate.add(i); caselle[i].textContent = mostra(c.p[i]); caselle[i].classList.add("ok"); fb.className = "t-fb ok"; fb.textContent = T("Sì! «" + mostra(c.p[i]) + "» +1"); conta(); }
      inp.value = ""; inp.focus(); };
    inp.addEventListener("keydown", e => { if (e.key === "Enter") prova(); });
    app.append(el("div", { class: "t-scrivi" }, inp, el("button", { type: "button", class: "t-btn", on: { click: prova } }, T("C'è?"))));
    setTimeout(() => inp.focus(), 50);
  }
  app.append(fb, el("div", { class: "t-azioni" },
    el("button", { type: "button", class: "t-btn t-btn2", title: T("Per una parola giusta che non è sulla carta"), on: { click(){ if (finito) return; extra++; conta(); fb.className = "t-fb ok"; fb.textContent = T("+1 punto dall'insegnante"); } } }, T("➕ 1 punto extra")),
    el("button", { type: "button", class: "t-btn", on: { click: chiudi } }, T("⏹ Fine turno"))));

  const durata = S.tempo, t0 = Date.now();
  clearInterval(timer);
  const tic = () => { if (!durata){ sec.textContent = ""; tempoBar.style.display = "none"; return; }
    const resta = Math.max(0, durata - Math.floor((Date.now() - t0) / 1000));
    sec.textContent = "⏱ " + resta; sec.classList.toggle("poco", resta <= 10);
    tempoBar.firstChild.style.width = (100 * resta / durata) + "%";
    if (!resta) chiudi(); };
  tic(); if (durata) timer = setInterval(tic, 250);

  function chiudi(){
    if (finito) return; finito = true; clearInterval(timer);
    const s = chi(), p = trovate.size + extra; s.punti += p; s.carte.push(T(c.t) + ": " + p);
    setTimeout(() => {
      caselle.forEach((b, i) => { b.textContent = mostra(c.p[i]); b.classList.toggle("ok", trovate.has(i)); b.classList.toggle("persa", !trovate.has(i)); b.disabled = true; });
      app.querySelectorAll(".t-scrivi, .t-azioni").forEach(x => x.remove());
      fb.className = "t-fb ok"; fb.textContent = T(s.nome + ": +" + p + (p === 1 ? " punto" : " punti"));
      G.turno++;
      app.append(classifica(), el("div", { class: "t-azioni" }, el("button", { type: "button", class: "t-btn", on: { click: annuncio } },
        T(G.turno >= G.totale ? "🏆 Classifica finale" : "▶ Prossima carta"))));
    }, trovate.size === 8 ? 900 : 0);
  }
}
function fine(){
  app.innerHTML = "";
  const ord = G.squadre.slice().sort((x, y) => y.punti - x.punti);
  const max = ord[0].punti, vincitori = ord.filter(s => s.punti === max).map(s => s.nome);
  app.append(el("h1", {}, T("🏆 Classifica")),
    el("p", { class: "t-vince" }, T(vincitori.length > 1 ? "Pareggio! " + vincitori.join(" e ") : "Vince " + vincitori[0] + "!")),
    el("ol", { class: "t-finale" }, ord.map(s => el("li", {}, el("strong", {}, s.nome), el("b", {}, s.punti + (s.punti === 1 ? T(" punto") : T(" punti"))), el("small", {}, s.carte.join(" · "))))));
  const righe = () => ord.map((s, i) => (i + 1) + ". " + s.nome + ": " + s.punti + " punti");
  if (window.bottoniInvio) app.append(bottoniInvio(T("Taboo al contrario · " + D.libro), righe, { classe: "t-btn", maiuscolo: UP }));
  app.append(el("div", { class: "t-azioni" },
    el("button", { type: "button", class: "t-btn", on: { click: parti } }, T("🔁 Gioca ancora")),
    el("button", { type: "button", class: "t-btn t-btn2", on: { click: inizio } }, T("⚙️ Cambia squadre"))));
}

/* --- stampa: carte da ritagliare, 8 per foglio A4 --- */
function stampa(){
  let z = document.getElementById("t-stampa"); if (z) z.remove();
  z = el("div", { id: "t-stampa" });
  const carte = carteScelte();
  for (let i = 0; i < carte.length; i += 8){
    const foglio = el("div", { class: "s-foglio" });
    carte.slice(i, i + 8).forEach(c => foglio.append(el("div", { class: "s-carta" },
      el("div", { class: "s-testa" }, el("span", {}, T((D.voce || "Unità") + " " + c.u)), el("strong", {}, T(c.t))),
      el("div", { class: "s-corpo" }, el("img", { src: c.img, alt: "" }),
        el("ol", {}, c.p.map(p => el("li", {}, mostra(p))))),
      el("div", { class: "s-piede" }, T("Taboo al contrario · " + D.sigla + " · 1 punto per parola")))));
    z.append(foglio);
  }
  document.body.append(z);
  const imgs = [...z.querySelectorAll("img")];
  Promise.all(imgs.map(im => im.complete ? 1 : new Promise(r => { im.onload = im.onerror = r; }))).then(() => setTimeout(() => window.print(), 100));
}

inizio();
})();
