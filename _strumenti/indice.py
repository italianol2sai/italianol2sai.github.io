"""Genera la pagina principale del sito (index.html) leggendo elenco.html.

elenco.html è la pagina di prima (tutte le sezioni apribili): resta online come «elenco completo»
ed è la fonte di tutte le attività. Per aggiungere un'attività si copia un blocco <a class="item">
in elenco.html (con il tag del livello) e si rilancia questo script; su GitHub lo fa da solo
l'azione .github/workflows/indice.yml quando cambia elenco.html.
La pagina nuova ha 4 viste (studenti, per argomento, per livello, tabella), ricerca, filtri,
«Ultime aggiunte» e «Riprendi da dove eri». I link con #sezione (es. /#casa) aprono la parte giusta.

Uso:  python3 _strumenti/indice.py                      -> index.html
      python3 _strumenti/indice.py --standalone FILE    -> file unico con link assoluti (anteprima)
"""
import html, json, os, re, sys
from urllib.parse import urljoin
from collections import Counter

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SITE = "https://italianol2sai.github.io/"

# ---- argomenti (schede) -------------------------------------------------
TOPICS = [
    ("primi-passi", "🔤", "Primi passi (A0)"),
    ("casa", "🏠", "La casa"),
    ("cucina", "🍝", "Il cibo e la cucina"),
    ("vestiti", "👕", "I vestiti"),
    ("salute", "🩺", "La salute"),
    ("citta", "🏙️", "La città"),
    ("lavoro", "💼", "Il lavoro"),
    ("famiglia", "👨‍👩‍👧", "La famiglia"),
    ("vivere-italia", "🇮🇹", "Vivere in Italia e educazione civica"),
    ("grammatica", "🧩", "Grammatica"),
    ("video", "🎬", "Videogrammatica"),
    ("percorsi", "📒", "Percorsi e schede"),
    ("altri", "🗂️", "Altri argomenti e letture"),
    ("attualita", "📰", "Tempo libero, feste e società"),
    ("letture", "🎧", "Letture e ascolti"),
    ("scrivere", "✍️", "Scrivere e argomentare"),
    ("lessico", "💬", "Lessico, stile e varietà dell'italiano"),
    ("verifiche", "📝", "Verifiche e simulazioni d'esame"),
]
# id di sezione di index.html -> argomento (si cerca dalla sezione più interna)
SEC2TOPIC = {
    "primi-passi": "primi-passi", "primi-passi-giochi": "primi-passi",
    "casa": "casa", "casa-giochi": "casa", "cucina": "cucina",
    "vestiti": "vestiti", "vestiti-giochi": "vestiti",
    "salute": "salute", "salute-giochi": "salute",
    "citta": "citta", "a1-orientarsi": "citta",
    "lavoro": "lavoro", "lavoro-giochi": "lavoro", "famiglia": "famiglia",
    "educazione-civica": "vivere-italia", "a1-vivere-italia": "vivere-italia", "a2-vivere-italia": "vivere-italia",
    "a1-verbi": "grammatica", "a1-verbi-giochi": "grammatica", "a1-nomi": "grammatica", "a1-nomi-giochi": "grammatica",
    "a1-frase": "grammatica", "a1-preposizioni": "grammatica", "a1-grammatica-extra": "grammatica",
    "a2-grammatica-sito": "grammatica", "a2-grammatica": "grammatica", "b1-grammatica": "grammatica",
    "a1-videogrammatica": "video", "a2-videogrammatica": "video",
    "a1-eserciziario": "percorsi", "alfa-percorso": "percorsi", "a2-vivere-insieme": "percorsi", "b1-cittadini": "percorsi", "a1-percorso": "percorsi", "a2-percorso": "percorsi",
    "a1-argomenti": "altri", "a2-argomenti": "altri",
    "b1": "grammatica", "b2": "grammatica", "c1": "grammatica", "c2": "grammatica",
    "esami": "verifiche",
    "a1": "altri", "a2": "altri",
}
# livelli B1-C2: argomento scelto dalla pagina (se non c'è, resta "grammatica")
HREF2TOPIC = {
    "tempo-libero/": "attualita", "feste/": "attualita", "in-vacanza/": "attualita",
    "ristorante/": "cucina", "letture/macchina": "letture", "https://www.raiplaysound.it": "letture",
    "https://audio-lingua.eu": "letture", "https://kahoot.it/challenge/02754690": "vivere-italia",
    "giochi/c2.html": "lessico",
    "b1-cronaca/": "attualita", "b1-vacanze/": "attualita", "b1-tempo-libero/": "attualita",
    "avanzato/b2-passivo-ambiente": "attualita", "avanzato/b2-congiuntivo-opinioni": "attualita",
    "avanzato/b2-congiuntivo-passato-cinema": "attualita",
    "b1-lavoro/": "lavoro", "b1-problemi/": "casa",
    "avanzato/b2-argomentare": "scrivere", "avanzato/c1-registro-formale": "scrivere",
    "avanzato/c1-saggio-breve": "scrivere",
    "avanzato/c1-linguaggio-burocratico": "vivere-italia",
    "avanzato/b2-lingua-dialetti": "lessico", "avanzato/c1-lingua-che-cambia": "lessico",
    "avanzato/c2-modi-di-dire": "lessico", "avanzato/c2-sfumature-lessico": "lessico",
    "avanzato/c2-varieta-italiano": "lessico", "avanzato/c2-punteggiatura-stile": "lessico",
}
EXERCISE_SITES = ("impariamoitaliano", "onlineitalianclub")
TYPES = [
    ("lezione", "📘", "Lezione"),
    ("flashcard", "🃏", "Flashcard"),
    ("esercizi", "📱", "Esercizi"),
    ("giochi", "🎲", "Giochi e quiz"),
    ("escape", "🔐", "Escape room"),
    ("video", "🎬", "Video"),
    ("verifica", "📝", "Verifiche"),
]
LEVELS = ["A0", "A1", "A2", "B1", "B2", "C1", "C2"]
GAME_SITES = ("wordwall", "kahoot", "learningapps", "languageguide", "impariamoitaliano", "onlineitalianclub",
              "italianonline", "quizlet", "liveworksheets", "wordwall.net")


def parse():
    h = open(os.path.join(ROOT, "elenco.html"), encoding="utf8").read()
    h = re.sub(r"<!--.*?-->", "", h, flags=re.S)
    tok = re.compile(r'<details([^>]*)>|</details>|<a class="item([^"]*)" href="([^"]+)"[^>]*>(.*?)</a>', re.S)
    stack, items = [], []
    for m in tok.finditer(h):
        s = m.group(0)
        if s.startswith("<details"):
            i = re.search(r'id="([^"]+)"', m.group(1))
            stack.append(i.group(1) if i else None)
        elif s == "</details>":
            stack.pop()
        else:
            b = m.group(4)
            t = re.search(r"<strong>(.*?)</strong>", b, re.S)
            d = re.search(r"</strong>\s*<span>(.*?)</span>", b, re.S)
            tag = re.search(r'class="tag">(.*?)</span>', b)
            title = re.sub(r'<span class="tag">.*?</span>', "", t.group(1)) if t else ""
            clean = lambda x: html.unescape(re.sub(r"<.*?>", "", x)).strip()
            items.append(dict(secs=[x for x in stack if x], href=m.group(3), title=clean(title),
                              desc=clean(d.group(1)) if d else "", tag=tag.group(1) if tag else ""))
    return items


def classify(it):
    href, title, desc = it["href"], it["title"], it["desc"]
    ext = href.startswith("http")
    low = href.lower()
    if "flashcard" in low or "flashcard" in desc.lower():
        ty = "flashcard"
    elif "drive.google.com" in low or "youtube.com" in low or "youtu.be" in low:
        ty = "video"
    elif low.startswith(("missione-", "escape-room")):
        ty = "escape"
    elif ext and any(g in low for g in EXERCISE_SITES):
        ty = "esercizi"
    elif ext and any(g in low for g in GAME_SITES):
        ty = "giochi"
    elif low.startswith(("giochi/", "taboo/")) or title.lower().startswith("giochi"):
        ty = "giochi"
    elif low.endswith("esercizi.html") or low.startswith("eserciziario-a1/") or title.lower().startswith(("esercizi", "scheda")):
        ty = "esercizi"
    elif low.startswith(("esami/", "verifica-a2", "quiz/")) or title.lower().startswith(("verifica", "simulazione", "test", "quiz")):
        ty = "verifica"
    elif ext:
        ty = "giochi"
    else:
        ty = "lezione"
    # argomento
    tp = "altri"
    for s in reversed(it["secs"]):
        if s in SEC2TOPIC:
            tp = SEC2TOPIC[s]
            break
    for k, v in HREF2TOPIC.items():
        if href.startswith(k):
            tp = v
    if ty == "verifica" and (tp == "altri" or (it["secs"] and it["secs"][0] in ("b1", "b2", "c1", "c2"))):
        tp = "verifiche"
    # livello
    lv = [x for x in LEVELS if re.search(r"\b" + x + r"\b", it["tag"])]
    if not lv:
        top = it["secs"][0] if it["secs"] else ""
        fixed = {"primi-passi": ["A0"], "b1": ["B1"], "b2": ["B2"], "c1": ["C1"], "c2": ["C2"]}
        if top in fixed:
            lv = fixed[top]
        elif top == "a1":
            lv = ["A2"] if "a2" in it["secs"] else ["A1"]
    return ty, tp, lv, ext


def folder(href):
    return "" if href.startswith("http") else href.split("/")[0]


def added_dates():
    """Data (timestamp) in cui ogni file del sito è stato aggiunto, dalla storia git."""
    import subprocess
    out = subprocess.run(["git", "-C", ROOT, "log", "--diff-filter=A", "--name-only", "--format=@%ct", "--", "."],
                         capture_output=True, text=True).stdout
    dates, cur = {}, 0
    for line in out.splitlines():
        if line.startswith("@"):
            cur = int(line[1:])
        elif line:
            dates.setdefault(line, cur)  # il log va dal più nuovo al più vecchio: teniamo la prima aggiunta
            dates[line] = cur
    return dates


def build():
    items, seen = [], set()
    for it in parse():
        if it["href"] in seen:
            continue
        seen.add(it["href"])
        ty, tp, lv, ext = classify(it)
        items.append(dict(t=it["title"], h=it["href"], ty=ty, tp=tp, lv=lv, x=1 if ext else 0))
    # livello mancante: si prende quello della lezione nella stessa cartella (es. casa/ -> casa/esercizi.html)
    lvdir = {}
    for i in items:
        if i["lv"] and folder(i["h"]) and not i["h"].endswith("esercizi.html"):
            lvdir.setdefault(folder(i["h"]), i["lv"])
    for i in items:
        if not i["lv"]:
            i["lv"] = list(lvdir.get(folder(i["h"]), []))
    # data di aggiunta, per «Ultime aggiunte»
    dates = added_dates()
    for i in items:
        if not i["x"]:
            p = i["h"].split("#")[0]
            p = p + "index.html" if p.endswith("/") or not p else p
            if p in dates:
                i["d"] = dates[p]
    # link vecchi con #sezione (es. italianol2sai.github.io/#casa): che cosa aprire nella pagina nuova
    hashes = {}
    for sec, tp in SEC2TOPIC.items():
        pre = sec.split("-")[0].upper()
        hashes[sec] = ["schede", tp, pre if pre in LEVELS else ""]
    for L in ("a1", "a2", "b1", "b2", "c1", "c2"):
        hashes[L] = ["livelli", "", L.upper()]
    return dict(hash=hashes, topics=[dict(id=a, icon=b, name=c) for a, b, c in TOPICS],
                types=[dict(id=a, icon=b, name=c) for a, b, c in TYPES], levels=LEVELS, items=items)


# ---- «cerca dentro le pagine» (2026-12-14, Erila: «trova un modo per farmi trovare più facilmente le attività») ----
# Per ogni attività del sito si leggono le parole che stanno DENTRO la pagina (titoli delle sezioni, carte dei giochi,
# unità, descrizione dell'elenco) e si scrivono in cerca.json. La home e l'area docenti le usano nella ricerca,
# e mostrano «trovato dentro: …» con il link diretto alla parte giusta (es. Taboo → unità 11 «Frutta e verdura»).
VUOTE = set("il lo la le gli i di da in con su per tra fra un una uno del della dei delle degli al alla ai alle e o a che è non si ci ne mi ti".split())
def _testo(x):
    return re.sub(r"\s+", " ", html.unescape(re.sub(r"<.*?>", " ", x))).strip()

def contenuto(it):
    """(parole chiave, sotto-voci [[etichetta, link], ...]) della pagina di un'attività."""
    href = it["h"]
    if href.startswith("http"):
        return "", []
    path = href.split("#")[0]
    path = path + "index.html" if path.endswith("/") or not path else path
    f = os.path.join(ROOT, path)
    if not os.path.isfile(f):
        return "", []
    src = open(f, encoding="utf8", errors="ignore").read()
    pezzi, sotto = [], []
    t = re.search(r"<title>(.*?)</title>", src, re.S)
    if t:
        pezzi.append(_testo(t.group(1)))
    for m in re.finditer(r"<h([1-3])([^>]*)>(.*?)</h\1>", src, re.S):
        tx = _testo(m.group(3))
        if not tx or len(tx) > 90:
            continue
        pezzi.append(tx)
        i = re.search(r'id="([^"]+)"', m.group(2))
        if i and m.group(1) in "23":
            sotto.append([tx, href.split("#")[0] + "#" + i.group(1)])
    # giochi con carte (Taboo al contrario): titolo di ogni carta, parole e link all'unità
    j = src.find("window.TABOO = ")
    if j >= 0:
        try:
            D, _ = json.JSONDecoder().raw_decode(src[j + 15:])
            unita = D.get("unita", [])
            for c in D.get("carte", []):
                u = c.get("u")
                nome = unita[u - 1] if u and u <= len(unita) else ""
                pezzi.append(c.get("t", "") + " " + " ".join(x.replace("|", " ") for x in c.get("p", [])) + " " + nome)
                sotto.append([c.get("t", "") + (" (unità %s%s)" % (u, " · " + nome if nome else "") if u else ""), href.split("?")[0] + "?u=%s" % u])
        except Exception as e:
            print("taboo non letto:", href, e)
    # altri giochi e pagine con dati: titoli brevi scritti nei dati ("t", "titolo", "tema")
    for m in re.finditer(r'"(?:titolo|tema|argomento)"\s*:\s*"([^"]{3,60})"', src):
        pezzi.append(m.group(1))
    parole, viste = [], set()
    for w in re.findall(r"[A-Za-zÀ-ÿ'’]+", " ".join(pezzi + [it.get("desc", "")])):
        k = w.lower().strip("'’")
        if len(k) > 2 and k not in VUOTE and k not in viste:
            viste.add(k); parole.append(k)
    # sotto-voci senza doppioni, al massimo 40 per pagina
    vs, out = set(), []
    for e in sotto:
        if e[0] and (e[0], e[1]) not in vs:
            vs.add((e[0], e[1])); out.append(e)
    return " ".join(parole)[:1500], out[:40]


def scrivi_cerca(data, descr):
    cerca = {}
    for it in data["items"]:
        k, s = contenuto(dict(it, desc=descr.get(it["h"], "")))
        if k or s:
            cerca[it["h"]] = dict(k=k, **({"s": s} if s else {}))
    out = os.path.join(ROOT, "cerca.json")
    open(out, "w", encoding="utf8").write(json.dumps(cerca, ensure_ascii=False, separators=(",", ":")))
    print("scritto", out, len(cerca), "pagine,", os.path.getsize(out) // 1024, "KB")


TEMPLATE = open(os.path.join(ROOT, "_strumenti", "indice.html"), encoding="utf8").read()


def main():
    data = build()
    if "--standalone" not in sys.argv:
        scrivi_cerca(data, {it["href"]: it["desc"] for it in parse()})
    c = Counter(i["ty"] for i in data["items"])
    print(len(data["items"]), "attività;", dict(c), "senza livello:", sum(1 for i in data["items"] if not i["lv"]))
    page = TEMPLATE.replace("__DATA__", json.dumps(data, ensure_ascii=False))
    if "--standalone" in sys.argv:
        out = sys.argv[sys.argv.index("--standalone") + 1]
        # pagina fuori dal sito (anteprima): niente <base>, link assoluti che si aprono in una scheda nuova
        for it in data["items"]:
            it["h"] = urljoin(SITE, it["h"])
        page = TEMPLATE.replace("__DATA__", json.dumps(data, ensure_ascii=False))
        page = page.replace('<base href="__BASE__">', '<base target="_blank">').replace('href="../"', 'href="%s"' % SITE)
    else:
        out = os.path.join(ROOT, "index.html")
        page = page.replace('<base href="__BASE__">\n', "").replace('href="../"', 'href="./"')
    open(out, "w", encoding="utf8").write(page)
    print("scritto", out)


if __name__ == "__main__":
    main()
