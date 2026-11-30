"""La ruota delle lettere (A0/Alfa): gira la ruota, esce una lettera, trova la parola di 2 sillabe che
comincia con quella lettera e poi componila con le sillabe.
Scrive ruota/img/*.webp (nomi nascosti) e ruota/dati.js.   Uso: python3 _strumenti/ruota.py
Immagini: illustrazioni già sul sito (flashcard senza la scritta sotto, tavole Canva delle lettere ponte)."""
import base64, hashlib, json, os
from PIL import Image, ImageChops

R = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
os.chdir(R)

# parola, sillabe, immagine (file flashcard oppure "ponte" = tavole Canva delle lettere ponte)
PAROLE = [
    ("MANO", "MA-NO", "flashcard-salute/img/02-la-mano.png"),
    ("MENTA", "MEN-TA", "ponte"), ("MONDO", "MON-DO", "ponte"),
    ("LATTE", "LAT-TE", "flashcard-cucina/img/02-il-latte.png"),
    ("LETTO", "LET-TO", "flashcard-casa/img/03-il-letto.png"),
    ("PANE", "PA-NE", "flashcard-cucina/img/01-il-pane.png"),
    ("PALMA", "PAL-MA", "ponte"), ("POLPO", "POL-PO", "ponte"), ("PONTE", "PON-TE", "ponte"),
    ("PORTA", "POR-TA", "ponte"), ("PANDA", "PAN-DA", "ponte"),
    ("PASTA", "PA-STA", "flashcard-cucina/img/08-la-pasta.png"),
    ("PESCE", "PE-SCE", "flashcard-cucina/img/07-il-pesce.png"),
    ("PIEDE", "PIE-DE", "flashcard-salute/img/03-il-piede.png"),
    ("CASA", "CA-SA", "flashcard-casa/img/01-la-casa.png"),
    ("CALZA", "CAL-ZA", "ponte"), ("CAMPO", "CAM-PO", "ponte"), ("CARTA", "CAR-TA", "ponte"), ("CARNE", "CAR-NE", "ponte"),
    ("SOLDI", "SOL-DI", "ponte"), ("SALTO", "SAL-TO", "ponte"), ("SCARPA", "SCAR-PA", "ponte"),
    ("BOCCA", "BOC-CA", "flashcard-salute/img/06-la-bocca.png"),
    ("BORSA", "BOR-SA", "ponte"), ("BOMBA", "BOM-BA", "ponte"), ("BANCA", "BAN-CA", "ponte"), ("BARCA", "BAR-CA", "ponte"),
    ("TENDA", "TEN-DA", "ponte"), ("TORTA", "TOR-TA", "ponte"),
    ("VOLPE", "VOL-PE", "ponte"), ("VENTO", "VEN-TO", "ponte"),
    ("DENTE", "DEN-TE", "ponte"), ("DOLCE", "DOL-CE", "ponte"),
    ("NASO", "NA-SO", "flashcard-salute/img/05-il-naso.png"),
]
# le lettere della ruota (solo quelle con parole)
LETTERE = ["M", "P", "C", "S", "B", "T", "V", "D", "L", "N"]

def nome_img(w): return "img/" + hashlib.md5(("ruota-" + w).encode()).hexdigest()[:10] + ".webp"

def ponte_img():
    t = open("lettere-ponte/parole.js", encoding="utf-8").read()
    d = json.loads(t[t.index("{"):t.rindex("}") + 1])
    return {b["w"]: "lettere-ponte/" + b["im"] for b in d["bank"] if b.get("im")}

def quadrato(im):
    bg = Image.new("RGB", im.size, (255, 255, 255))
    diff = ImageChops.difference(im, bg).convert("L").point(lambda v: 255 if v > 18 else 0)
    im = im.crop(diff.getbbox() or (0, 0) + im.size)
    s = max(im.size) + 24
    sq = Image.new("RGB", (s, s), (255, 255, 255)); sq.paste(im, ((s - im.width) // 2, (s - im.height) // 2))
    return sq.resize((256, 256), Image.LANCZOS)

def audio(w):
    sl = w.lower()
    for d, rel in [("sillabe/audio", "../sillabe/audio"), ("lettere-ponte/audio", "../lettere-ponte/audio"),
                   ("sillabe-difficili/audio", "../sillabe-difficili/audio")]:
        for ext in (".wav", ".mp3", ".m4a"):
            if os.path.exists(os.path.join(d, sl + ext)): return rel + "/" + sl + ext
    return None

def main():
    os.makedirs("ruota/img", exist_ok=True)
    pi = ponte_img()
    parole = []
    for w, sil, src in PAROLE:
        assert w[0] in LETTERE and sil.replace("-", "") == w, w
        out = "ruota/" + nome_img(w)
        if src == "ponte":
            im = Image.open(pi[w]).convert("RGB")
        else:  # flashcard: tolgo la scritta sotto («LA MANO»)
            im = Image.open(src).convert("RGB"); im = im.crop((0, 0, im.width, int(im.height * 0.70)))
        quadrato(im).save(out, "WEBP", quality=82)
        parole.append({"w": w, "s": sil.split("-"), "im": nome_img(w), "a": audio(w)})
    # sillabe che si possono ascoltare (registrate da Erila)
    sill = {}
    for p in parole:
        for s in p["s"]:
            a = audio(s)
            if a: sill[s] = a
    lett = {}
    for l in LETTERE:
        a = audio(l)
        if a and l in "LMNR": lett[l] = a   # solo il SUONO della lettera (lll, mmm…), mai il nome
    dati = {"lettere": LETTERE, "suonoLettera": lett, "sillabe": sill}
    # le parole sono nascoste (base64) come negli altri giochi
    dati["p"] = base64.b64encode(json.dumps(parole, ensure_ascii=False).encode()).decode()
    with open("ruota/dati.js", "w", encoding="utf-8") as f:
        f.write("/* creato da _strumenti/ruota.py: non modificare a mano */\nwindow.RUOTA = "
                + json.dumps(dati, ensure_ascii=False, indent=1) + ";\n")
    print(len(parole), "parole,", len(sill), "sillabe con audio,", [p["w"] for p in parole if not p["a"]], "senza audio")

if __name__ == "__main__":
    main()
