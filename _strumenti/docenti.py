"""Pagina docenti (docenti/index.html, 2026-11-30, Erila: «una pagina solo per i docenti dove inserire le classi … e
definire da lì il programma e il sillabo», «dobbiamo sapere anche da che libri reali sono tratti gli argomenti»).
Questo script crea docenti/fonti.js: per ogni attività del sito, da dove viene (libro usato come traccia, documenti
ufficiali, corso Classroom, oppure creato da noi). I libri vengono da manuali.html (rilanciare prima manuali.py);
le altre fonti sono scritte qui sotto. Le classi stanno in docenti/classi.js, il sillabo in docenti/sillabo.js.
Uso: python3 _strumenti/docenti.py"""
import html, json, os, re

RADICE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
os.chdir(RADICE)

NOTA_LIBRO = "Solo gli argomenti del libro: testi ed esercizi scritti nuovi per il sito"
fonti = {}  # prefisso href -> [tipo, fonte, nota]

# 1) libri, da manuali.html
s = open("manuali.html", encoding="utf-8").read()
for d in re.findall(r"<details.*?</details>", s, re.S):
    libro = html.unescape(re.sub(r"<[^>]+>", "", re.search(r"<summary>.*?<b>(.*?)</b>", d, re.S).group(1))).strip()
    for h in re.findall(r'href="([^"#]+)', d):
        cart = h if "/" not in h.rstrip("/") or h.startswith(("eserciziario-a1/", "percorso-a1-a2/", "grammatica/", "avanzato/", "cucina-pro/")) else h.split("/")[0] + "/"
        fonti[cart] = ["libro", libro, NOTA_LIBRO]

# 2) altre fonti (dai commenti degli script in _strumenti)
ALTRE = {
 "agenzia-entrate/": ["ufficiale", "Documenti dell'Agenzia delle Entrate", "Testi riscritti in parole semplici"],
 "codice-fiscale/": ["ufficiale", "Agenzia delle Entrate · modello AA4/8", "Testi riscritti in parole semplici"],
 "cie/": ["ufficiale", "Guida CIE e app CieID (Ministero dell'Interno)", "Testi riscritti in parole semplici"],
 "raccolta-differenziata/": ["libro", "Università per Stranieri di Siena (differenziata.pdf) e scheda Adgblog", NOTA_LIBRO],
 "mangiare-sano/": ["corso", "Schede di educazione alimentare mandate da Erila", "Temi delle schede, testi nuovi per adulti"],
 "tipi-di-carne/": ["corso", "Unità «Dal macellaio» mandata da Erila", "Testi e disegni nuovi"],
 "letture/": ["corso", "Moduli Google del corso Classroom di Erila", "Testi riscritti in parole semplici"],
 "parole/": ["corso", "Giochi del corso Classroom (Wordwall, Kahoot…)", "Esercizi nuovi sugli stessi argomenti"],
 "aereo-viaggi/": ["verificare", "Cartella «drive» di Erila (libro da verificare)", NOTA_LIBRO],
 "albergo/": ["verificare", "Cartella «drive» di Erila (libro da verificare)", NOTA_LIBRO],
 "meccanico/": ["verificare", "Cartella «drive» di Erila (libro da verificare)", NOTA_LIBRO],
 "casalinghi/": ["verificare", "Cartella «drive» di Erila (libro da verificare)", NOTA_LIBRO],
 "esami/b2-1.html": ["modello", "Struttura dei quaderni d'esame CILS (giugno 2026)", "Solo la struttura delle prove; testi nuovi"],
 "esami/c1-1.html": ["modello", "Struttura dei quaderni d'esame CILS (giugno 2026)", "Solo la struttura delle prove; testi nuovi"],
 "esami/": ["modello", "Modello delle prove d'esame per adulti stranieri (A2 integrazione, CILS, cittadinanza)", "Solo la struttura delle prove; testi nuovi"],
}
for k, v in ALTRE.items():
    fonti.setdefault(k, v)

TIPI = {
 "libro": "📕 Da un libro (riscritto)",
 "ufficiale": "🏛️ Documenti ufficiali",
 "corso": "🗂️ Dai materiali del corso",
 "modello": "📝 Sul modello d'esame",
 "verificare": "❓ Fonte da verificare",
 "nostro": "✏️ Creato da noi",
}
with open("docenti/fonti.js", "w", encoding="utf-8") as f:
    f.write("/* Creato da _strumenti/docenti.py: NON modificare a mano. Da dove viene ogni attività del sito.\n"
            "   Chiave = inizio dell'indirizzo (cartella o pagina). Se un'attività non c'è: «Creato da noi». */\n")
    f.write("window.FONTI_TIPI = %s;\n" % json.dumps(TIPI, ensure_ascii=False))
    f.write("window.FONTI = {\n%s\n};\n" % ",\n".join(" %s: %s" % (json.dumps(k), json.dumps(v, ensure_ascii=False)) for k, v in sorted(fonti.items())))
print(len(fonti), "fonti scritte in docenti/fonti.js")
