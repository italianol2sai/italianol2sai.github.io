"""Crea le pagine dei TEST ADATTIVI (comune/adattivo.js). Richiesta di Erila 2026-11-30: «test adattivi…
serve per mantenere sempre la motivazione». A costo zero: niente IA, tutto gira nel browser dello studente.
Ogni test è una banca di domande su tre gradini (d: 0 = BASE, 1 = MEDIO, 2 = AVANZATO), ognuna con un argomento (tema).
Le risposte giuste vanno nel campo k e finiscono in base64: la pagina non le mostra mai.
Uso: python3 _strumenti/test_adattivo.py   (dalla cartella principale del sito)
Per un test nuovo: scrivere un file _strumenti/test_<argomento>.py con TEST = (percorso, dati) e aggiungerlo sotto."""
import base64, json, os, random, sys

sys.path.insert(0, os.path.dirname(__file__))

def enc(k): return base64.b64encode(json.dumps(k, ensure_ascii=False).encode()).decode()

def scelta(d, tema, q, giusta, sbagliate, short=None, seed=None):
    """Domanda a scelta: le opzioni vengono mescolate (sempre nello stesso ordine, per rigenerare uguale)."""
    opts = [giusta] + list(sbagliate)
    random.Random(seed or q + giusta).shuffle(opts)
    it = {"d": d, "tema": tema, "q": q, "type": "choice", "opts": opts, "k": [giusta]}
    if short: it["short"] = short
    return it

def scrivi(d, tema, q, giuste, ph=None, short=None):
    it = {"d": d, "tema": tema, "q": q, "type": "text", "k": list(giuste)}
    if ph: it["ph"] = ph
    if short: it["short"] = short
    return it

PAGE = """<!doctype html>
<html lang="it">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title}</title>
<link rel="stylesheet" href="../comune/stile.css">
</head>
<body>
<main id="app"></main>
<script>window.TEST = {data};</script>
<script src="../comune/condividi.js?v=20261127c"></script>
<script src="../comune/adattivo.js?v=20261130a"></script>
</body>
</html>
"""

def build(path, data):
    out = dict(data)
    items = []
    for it in data["items"]:
        it = dict(it); it["k"] = enc(it["k"]); items.append(it)
    out["items"] = items
    for g in range(3):
        n = sum(1 for it in items if it["d"] == g)
        assert n >= 3, "%s: servono almeno 3 domande al gradino %d" % (path, g)
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8") as f:
        f.write(PAGE.format(title=data["title"].replace("&", "&amp;"), data=json.dumps(out, ensure_ascii=False, indent=1)))
    print("scritto", path, "(%d domande)" % len(items))

if __name__ == "__main__":
    from test_orologio import TEST as OROLOGIO
    for path, dati in [OROLOGIO]:
        build(path, dati)
