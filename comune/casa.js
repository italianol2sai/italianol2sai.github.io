/* Pulsante «🏠 Materiali» su ogni pagina del sito (Erila 2026-11-30: «devo poter tornare a tutti i materiali sempre»,
   anche dentro l'app installata, dove non c'è la barra del browser). Lo carica il blocco icone di _strumenti/favicon.py. */
(function () {
  var p = location.pathname;
  if (p === "/" || p === "/index.html" || p.indexOf("/docenti/") === 0) return;
  function via() {
    if (document.querySelector(".casa-btn")) return;
    var h1 = document.querySelector("h1");
    var t = h1 ? (h1.textContent || "").trim() : "";
    var maiusc = t && t === t.toUpperCase() && /[A-Z]/.test(t);
    var a = document.createElement("a");
    a.href = "/"; a.className = "casa-btn"; a.title = "Tutti i materiali";
    a.innerHTML = "🏠<span> " + (maiusc ? "MATERIALI" : "Materiali") + "</span>";
    var st = document.createElement("style");
    st.textContent = ".casa-btn{font:700 15px system-ui,sans-serif;padding:9px 14px;border-radius:999px;background:#1f8a4c;color:#fff!important;text-decoration:none!important;box-shadow:0 3px 12px rgba(0,0,0,.25);white-space:nowrap}" +
      ".casa-btn.fissa{position:fixed;left:12px;bottom:12px;z-index:9998}" +
      ".controls .casa-btn{box-shadow:none;margin:0 8px}" +
      "@media (max-width:560px){.casa-btn span{display:none}.casa-btn{padding:8px 11px;font-size:20px}.controls .casa-btn{margin:0 4px}}" +
      "@media print{.casa-btn{display:none!important}}";
    document.head.appendChild(st);
    var c = document.querySelector(".controls");
    var n = c && c.querySelector("#counter, .counter");
    if (n) n.parentNode.insertBefore(a, n);
    else { a.className += " fissa"; document.body.appendChild(a); }
  }
  if (document.readyState === "loading") document.addEventListener("DOMContentLoaded", via); else via();
})();
