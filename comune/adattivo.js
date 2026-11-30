/* Test adattivo — Italiano L2 ETNIE Bari (2026-11-30, richiesta di Erila: «test adattivi», a costo zero, senza IA).
   Ogni pagina definisce window.TEST e poi carica questo file. Dati creati da _strumenti/test_adattivo.py.
   Scopo (Erila): «serve per mantenere sempre la motivazione». Quindi:
   - si parte dal gradino MEDIO; DUE risposte giuste di fila → si sale; UN errore → si scende
     (regola 2 su / 1 giù: lo studente risponde bene circa 7 volte su 10);
   - messaggi sempre incoraggianti, una ⭐ per ogni risposta giusta, il record resta salvato;
   - alla fine prima «COSA SAI FARE BENE», poi «IL PROSSIMO PASSO» (gli argomenti da ripassare).
   Le risposte giuste (campo k) sono in base64 e NON vengono mai mostrate: solo ✓ / ✗.
   TEST = { title, sub, store, upper, n (quante domande), livelli:[3 nomi], temi:{codice:{t, link}},
            items:[{d:0|1|2, tema, q (html), type:"choice"|"text", opts?, ph?, k}] } */
(() => {
const T = window.TEST;
const KEY = "adatt:" + T.store;
const dec = s => JSON.parse(decodeURIComponent(escape(atob(s))));
const norm = s => String(s).toUpperCase().replace(/[’`´]/g,"'").normalize("NFD").replace(/[̀-ͯ]/g,"")
  .replace(/[.,!?;:«»"()]/g," ").replace(/\s+/g," ").replace(/ ?' ?/g,"'").trim();
const $ = id => document.getElementById(id);
function el(tag, attrs={}, text){ const e=document.createElement(tag); for(const k in attrs) e.setAttribute(k,attrs[k]); if(text!==undefined) e.textContent=text; return e; }
function html(tag, attrs, h){ const e=el(tag,attrs); e.innerHTML=h; return e; }
const load = () => { try{ return JSON.parse(localStorage.getItem(KEY)) || null; }catch(e){ return null; } };
const save = s => { try{ localStorage.setItem(KEY, JSON.stringify(s)); }catch(e){} };
const LIV = T.livelli || ["BASE","MEDIO","AVANZATO"];
const BRAVO = ["BRAVO!","OTTIMO!","GIUSTO!","CONTINUA COSÌ!","PERFETTO!"];
const CORAGGIO = ["QUASI! SBAGLIANDO SI IMPARA.","NON TI PREOCCUPARE, CAPITA A TUTTI.","CORAGGIO, VAI AVANTI!","NIENTE PAURA, LA PROSSIMA VA MEGLIO!"];
const caso = a => a[Math.floor(Math.random()*a.length)];
const N = Math.min(T.n || 12, T.items.length);

let S = load();
if(!S || S.v!==1) S = { v:1, cur:null, level:1, streak:0, done:[], fine:false, record:null };

if(T.upper) document.body.classList.add("upper");
const main = $("app");
main.append(html("a",{class:"back",href:"../"},"← Tutti i materiali"));
main.append(el("h1",{},T.title));
main.append(html("p",{class:"sub"}, T.sub || "Rispondi a una domanda alla volta. Se rispondi bene, la domanda dopo è più difficile. Se sbagli, è più facile. Alla fine vedi il tuo livello."));
const nomeSec = el("section"); nomeSec.append(el("h2",{},"👤 Nome e cognome"));
const nome = el("input",{type:"text",class:"w",id:"nome",autocomplete:"name"});
try{ nome.value = localStorage.getItem("studente-nome") || ""; }catch(e){}
nome.addEventListener("input",()=>{ try{ localStorage.setItem("studente-nome", nome.value.trim()); }catch(e){} });
nomeSec.append(nome); main.append(nomeSec);

// barra: domanda N di M + livello attuale (tre gradini)
const bar = el("div",{class:"adatt-bar"}); main.append(bar);
const qsec = el("section",{class:"adatt-q"}); main.append(qsec);
const fin = el("section",{id:"final"}); main.append(fin);

function pick(level){
  const used = new Set(S.done.map(d=>d.i));
  for(const off of [0,-1,1,-2,2]){
    const L = level+off; if(L<0||L>2) continue;
    const pool = T.items.map((it,i)=>i).filter(i=>T.items[i].d===L && !used.has(i));
    if(!pool.length) continue;
    // preferisco un argomento non ancora usato a questo livello
    const temi = new Set(S.done.map(d=>T.items[d.i].tema));
    const nuovi = pool.filter(i=>!temi.has(T.items[i].tema));
    const src = nuovi.length ? nuovi : pool;
    return src[Math.floor(Math.random()*src.length)];
  }
  return null;
}
function grade(it, val){
  const v = norm(val); if(!v) return false;
  return dec(it.k).some(a => norm(a)===v);
}
function drawBar(){
  bar.innerHTML = "";
  const n = Math.min(S.done.length + (S.fine?0:1), N);
  bar.append(html("span",{class:"adatt-n"},"DOMANDA <b>"+n+"</b> DI "+N));
  const sc = el("span",{class:"adatt-scala","aria-label":"LIVELLO: "+LIV[S.level]});
  LIV.forEach((l,i)=>sc.append(el("span",{class:"gr"+(i<=S.level?" on":"")+(i===S.level?" qui":"")},l)));
  bar.append(sc);
  const st = S.done.filter(d=>d.ok).length;
  bar.append(html("span",{class:"adatt-stelle"},"⭐ "+st));
}

function ask(){
  if(S.done.length>=N || S.fine){ S.fine=true; save(S); return finale(); }
  if(S.cur===null){ S.cur = pick(S.level); save(S); }
  if(S.cur===null){ S.fine=true; save(S); return finale(); }
  drawBar(); fin.hidden = true; qsec.hidden = false; qsec.innerHTML = "";
  const it = T.items[S.cur];
  qsec.append(html("div",{class:"adatt-testo"}, it.q));
  let get, inputs=[];
  if(it.type==="choice"){
    const wrap = el("div",{class:"opts adatt-opts"}); let val="";
    const bs = it.opts.map(o=>{ const b=el("button",{class:"tog",type:"button","aria-pressed":"false"},o);
      b.onclick=()=>{ if(wrap.dataset.locked) return; val=o; bs.forEach(x=>x.setAttribute("aria-pressed",String(x===b))); go.disabled=false; };
      wrap.append(b); return b; });
    qsec.append(wrap); get=()=>val; inputs=bs;
  } else {
    const inp = el("input",{type:"text",class:"w",autocomplete:"off",autocapitalize:"characters",spellcheck:"false"});
    if(it.ph) inp.placeholder = it.ph;
    inp.addEventListener("input",()=>{ go.disabled = !inp.value.trim(); });
    inp.addEventListener("keydown",e=>{ if(e.key==="Enter" && !go.disabled) go.click(); });
    qsec.append(inp); get=()=>inp.value; inputs=[inp]; setTimeout(()=>inp.focus(),50);
  }
  const go = el("button",{class:"btn",type:"button",style:"margin-top:14px"},"✅ Controlla"); go.disabled = true;
  const fb = el("p",{class:"fb","aria-live":"polite"});
  const next = el("button",{class:"btn",type:"button",style:"margin-top:10px"}, S.done.length+1>=N ? "📊 Vedi il risultato" : "Domanda successiva ▶");
  next.hidden = true;
  qsec.append(go, fb, next);
  go.onclick = () => {
    const ans = get(), ok = grade(it, ans);
    go.hidden = true; inputs.forEach(x=>{ x.disabled = true; });
    if(it.type!=="choice") inputs[0].classList.add(ok?"ok":"no");
    else inputs.forEach(b=>{ if(b.getAttribute("aria-pressed")==="true") b.classList.add(ok?"ok":"no"); });
    const prima = S.level;
    S.done.push({ i:S.cur, d:it.d, a:ans, ok });
    if(ok){ S.streak=(S.streak||0)+1; if(S.streak>=2 && S.level<2){ S.level++; S.streak=0; } }
    else { S.streak=0; S.level=Math.max(0, S.level-1); }
    S.cur = null; save(S); drawBar();
    const fineT = S.done.length>=N;
    let t = ok ? "✓ "+caso(BRAVO)+" +1 ⭐" : "✗ "+caso(CORAGGIO);
    if(!fineT && S.level>prima) t += " 🎉 SALI AL GRADINO "+LIV[S.level]+"!";
    else if(!fineT && ok && S.level===prima && S.level<2) t += " ANCORA UNA GIUSTA E SALI DI GRADINO!";
    fb.className = "fb " + (ok?"ok":"mid");
    fb.textContent = t;
    next.hidden = false; next.focus();
  };
  next.onclick = () => { ask(); window.scrollTo({top: bar.offsetTop-10, behavior:"smooth"}); };
}

// livello raggiunto: media pesata delle ultime domande (le prime servono a «trovare» il livello)
function stima(){
  const last = S.done.slice(-Math.max(4, Math.ceil(N/2)));
  let sum=0, w=0;
  last.forEach(d=>{ const v = d.ok ? d.d+0.5 : d.d-0.5; sum+=v; w++; });
  const x = w ? sum/w : 0;
  return Math.max(0, Math.min(2, Math.round(x)));
}
function righe(){
  const r = ["GRADINO RAGGIUNTO: "+LIV[stima()]+" · ⭐ "+S.done.filter(d=>d.ok).length+" GIUSTE SU "+S.done.length, ""];
  S.done.forEach((d,n)=>{ const it=T.items[d.i];
    r.push((n+1)+". ["+LIV[d.d]+"] "+(it.short||((T.temi[it.tema]||{}).t)||"")+": "+(d.a||"-")+" "+(d.ok?"✓":"✗")); });
  return r;
}
function finale(){
  drawBar(); qsec.hidden = true; fin.hidden = false; fin.innerHTML = "";
  fin.append(el("h2",{},"📊 Il tuo risultato"));
  const L = stima(), giuste = S.done.filter(d=>d.ok).length;
  const rec = S.record; const meglio = rec && (L>rec.L || (L===rec.L && giuste>rec.g));
  if(!rec || meglio || (L===rec.L && giuste===rec.g)) S.record = {L, g:giuste};
  save(S);
  fin.append(el("div",{class:"big"},"⭐ "+giuste),
             html("p",{class:"cons"},"HAI RISPOSTO BENE A <b>"+giuste+"</b> DOMANDE SU "+S.done.length+"."),
             html("p",{class:"fb ok"},"SEI ARRIVATO AL GRADINO <b>"+LIV[L]+"</b>."+(meglio?" 🎉 HAI MIGLIORATO IL TUO RECORD!":"")));
  if(rec && !meglio) fin.append(html("p",{class:"note"},"IL TUO RECORD: GRADINO "+LIV[rec.L]+", ⭐ "+rec.g+". RIFAI IL TEST PER BATTERLO!"));
  // per argomento
  const per = {};
  S.done.forEach(d=>{ const t=T.items[d.i].tema; per[t]=per[t]||{ok:0,n:0}; per[t].n++; if(d.ok) per[t].ok++; });
  const bene = Object.keys(per).filter(t=>per[t].ok*2>=per[t].n);
  if(bene.length){
    const box = el("div",{class:"box",style:"margin-top:14px"});
    box.append(html("p",{style:"margin:0 0 6px"},"<b>💪 COSA SAI FARE BENE</b>"));
    const ul = el("ul",{style:"margin:0;padding-left:20px"});
    bene.forEach(t=>ul.append(el("li",{},(T.temi[t]||{t}).t+(per[t].ok===per[t].n?" ✓":""))));
    box.append(ul); fin.append(box);
  }
  const rip = Object.keys(per).filter(t=>per[t].ok*2<per[t].n);
  if(rip.length){
    const box = el("div",{class:"box",style:"margin-top:14px"});
    box.append(html("p",{style:"margin:0 0 6px"},"<b>👣 IL PROSSIMO PASSO: RIPASSA</b>"));
    const ul = el("ul",{style:"margin:0;padding-left:20px"});
    rip.forEach(t=>{ const tm=T.temi[t]||{t}; const li=el("li");
      if(tm.link){ const a=el("a",{href:tm.link},tm.t); li.append(a); } else li.textContent=tm.t; ul.append(li); });
    box.append(ul); fin.append(box);
  } else fin.append(html("p",{class:"fb ok"},"🌟 BRAVISSIMO! TUTTO GIUSTO."));
  if(T.dopo) fin.append(html("p",{class:"note"},T.dopo));
  const fb = el("p",{class:"fb"});
  const send = el("button",{class:"btn",type:"button",style:"margin-top:12px"},"📤 Invia il risultato all'insegnante");
  const wa = el("button",{class:"btn",type:"button",style:"margin-top:12px;background:#25D366;border-color:#1ea952;color:#fff"},"💬 Invia con WhatsApp");
  const again = el("button",{class:"btn sec",type:"button",style:"margin:12px 0 0 8px"},"🔁 Rifai il test");
  send.onclick = ()=>window.condividi && window.condividi(T.title, righe(), fb);
  wa.onclick = ()=>window.whatsapp && window.whatsapp(T.title, righe(), fb);
  again.onclick = ()=>{ if(!confirm("Vuoi rifare il test da capo? Le domande cambiano.")) return; S={v:1,cur:null,level:1,streak:0,done:[],fine:false,record:S.record}; save(S); ask(); };
  fin.append(send," ",wa," ",again, fb);
}

// ===== stampa (regola di Erila 2026-11-24): scheda pulita con tutte le domande, divise per gradino, senza soluzioni
const pb = el("button",{class:"btn sec",type:"button",style:"margin:4px 0 14px"},"🖨️ Stampa il test");
main.insertBefore(pb, nomeSec);
const pr = el("div",{id:"adatt-stampa"}); document.body.append(pr);
pb.onclick = () => {
  pr.innerHTML = "";
  pr.append(el("h1",{},T.title), html("p",{class:"nd"},"NOME ____________________________ &nbsp; DATA ____________"));
  let n = 0;
  [0,1,2].forEach(L=>{
    const its = T.items.filter(it=>it.d===L && it.print!==false); if(!its.length) return;
    pr.append(el("h2",{},LIV[L]));
    its.forEach(it=>{ n++; const q=html("div",{class:"pq"},"<b>"+n+".</b> "+it.q);
      if(it.type==="choice") q.append(html("div",{class:"po"},it.opts.map(o=>"○ "+o).join(" &nbsp; ")));
      else q.append(html("div",{class:"pl"},"_______________________________________________"));
      pr.append(q); });
  });
  document.body.classList.add("in-stampa-adatt");
  setTimeout(()=>{ window.print(); document.body.classList.remove("in-stampa-adatt"); }, 50);
};

const css = el("style");
css.textContent =
  ".adatt-bar{display:flex;flex-wrap:wrap;gap:10px;align-items:center;justify-content:space-between;margin:0 0 12px}" +
  ".adatt-n{font-size:15px;color:var(--muted)}.adatt-stelle{font-weight:800;font-size:17px}" +
  ".adatt-scala{display:flex;gap:4px}.adatt-scala .gr{font-size:12px;font-weight:800;padding:4px 8px;border-radius:8px;background:var(--soft);color:var(--muted);border:2px solid var(--line)}" +
  ".adatt-scala .gr.on{background:var(--accent);color:#fff;border-color:var(--accent)}.adatt-scala .gr.qui{outline:3px solid var(--mid);outline-offset:1px}" +
  ".adatt-testo{font-size:20px;font-weight:700;margin-bottom:14px}.adatt-testo svg{display:block;margin:10px auto;max-width:200px;height:auto}" +
  ".adatt-opts{display:flex;flex-direction:column;gap:8px}.adatt-opts .tog{width:100%}" +
  ".adatt-q input[type=text]{width:100%;font-size:20px}" +
  "#adatt-stampa{display:none}" +
  "@media print{@page{size:A4;margin:15mm}body.in-stampa-adatt>*:not(#adatt-stampa){display:none!important}" +
  "body.in-stampa-adatt{background:#fff!important;color:#000!important}body.in-stampa-adatt #adatt-stampa{display:block!important;font-family:'Atkinson Hyperlegible',Arial,sans-serif;font-size:15pt;text-transform:uppercase}" +
  "#adatt-stampa h1{font-size:22pt;margin:0 0 4mm}#adatt-stampa h2{font-size:14pt;border-bottom:2px solid #000;margin:6mm 0 3mm}" +
  "#adatt-stampa .pq{break-inside:avoid;margin:0 0 5mm}#adatt-stampa .pq svg{width:32mm;height:auto;display:block;margin:2mm 0}#adatt-stampa .po{margin-top:2mm}#adatt-stampa .pl{margin-top:4mm}}";
document.head.append(css);

ask();
})();
