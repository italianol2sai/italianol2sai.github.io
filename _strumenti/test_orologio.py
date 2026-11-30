"""Test adattivo «L'OROLOGIO» (A1, 2026-11-30): primo test adattivo del sito, sulle stesse cose di orologio/.
Tutto in STAMPATELLO MAIUSCOLO (A1). Gradini: BASE = ore intere e mezza; MEDIO = quarto, meno, minuti, cifre;
AVANZATO = 24 ore, mattina/sera, A CHE ORA?, orari di uffici e treni. Uso: python3 _strumenti/test_adattivo.py"""
import os, sys
sys.path.insert(0, os.path.dirname(__file__))
from test_adattivo import scelta, scrivi
from unita_orologio import orologio, digitale, parole, varianti, cifre

TEMI = {
    "intere": {"t": "LE ORE INTERE (SONO LE TRE)", "link": "index.html"},
    "mezza": {"t": "LA MEZZA (E MEZZA)", "link": "index.html"},
    "quarto": {"t": "IL QUARTO (E UN QUARTO, MENO UN QUARTO)", "link": "index.html"},
    "minuti": {"t": "I MINUTI (E DIECI, MENO CINQUE)", "link": "index.html"},
    "cifre": {"t": "SCRIVERE L'ORA CON I NUMERI", "link": "esercizi.html"},
    "24ore": {"t": "LE 24 ORE (MATTINA, POMERIGGIO, SERA)", "link": "index.html"},
    "acheora": {"t": "A CHE ORA? DALLE… ALLE…", "link": "esercizi.html"},
}
CHE = "CHE ORE SONO?"
def clk(h, m): return CHE + orologio(h, m, 170)

ITEMS = [
    # ---------------- BASE
    scelta(0, "intere", clk(3, 0), "SONO LE TRE", ["SONO LE DODICI", "SONO LE SEI"], "OROLOGIO 3:00"),
    scelta(0, "intere", clk(9, 0), "SONO LE NOVE", ["SONO LE TRE", "SONO LE DODICI"], "OROLOGIO 9:00"),
    scelta(0, "intere", clk(1, 0), "È L'UNA", ["SONO LE DUE", "È MEZZOGIORNO"], "OROLOGIO 1:00"),
    scelta(0, "intere", clk(12, 0), "È MEZZOGIORNO", ["È L'UNA", "SONO LE SEI"], "OROLOGIO 12:00 (GIORNO)"),
    scelta(0, "intere", CHE + "<br>" + digitale(8, 0, True), "SONO LE OTTO", ["SONO LE DIECI", "SONO LE SETTE"], "DIGITALE 08:00"),
    scelta(0, "mezza", clk(7, 30), "SONO LE SETTE E MEZZA", ["SONO LE SEI E MEZZA", "SONO LE SETTE"], "OROLOGIO 7:30"),
    scelta(0, "mezza", clk(4, 30), "SONO LE QUATTRO E MEZZA", ["SONO LE SEI E MEZZA", "SONO LE CINQUE E MEZZA"], "OROLOGIO 4:30"),
    scelta(0, "mezza", CHE + "<br>" + digitale(10, 30, True), "SONO LE DIECI E MEZZA", ["SONO LE DIECI", "SONO LE UNDICI E MEZZA"], "DIGITALE 10:30"),
    scrivi(0, "intere", clk(6, 0) + "SCRIVI L'ORA CON I NUMERI.", cifre(6, 0) + ["6", "18", "LE 6", "SONO LE 6"], "ES. 5:00", "OROLOGIO 6:00 IN CIFRE"),
    # ---------------- MEDIO
    scelta(1, "quarto", clk(2, 15), "SONO LE DUE E UN QUARTO", ["SONO LE TRE MENO UN QUARTO", "SONO LE DUE E MEZZA"], "OROLOGIO 2:15"),
    scelta(1, "quarto", clk(5, 45), "SONO LE SEI MENO UN QUARTO", ["SONO LE CINQUE E UN QUARTO", "SONO LE CINQUE MENO UN QUARTO"], "OROLOGIO 5:45"),
    scelta(1, "quarto", clk(11, 45), "È MEZZOGIORNO MENO UN QUARTO", ["SONO LE UNDICI E UN QUARTO", "SONO LE UNDICI MENO UN QUARTO"], "OROLOGIO 11:45"),
    scelta(1, "minuti", clk(3, 10), "SONO LE TRE E DIECI", ["SONO LE DUE E DIECI", "SONO LE TRE MENO DIECI"], "OROLOGIO 3:10"),
    scelta(1, "minuti", clk(6, 50), "SONO LE SETTE MENO DIECI", ["SONO LE SEI MENO DIECI", "SONO LE SEI E DIECI"], "OROLOGIO 6:50"),
    scelta(1, "minuti", clk(9, 20), "SONO LE NOVE E VENTI", ["SONO LE DIECI MENO VENTI", "SONO LE NOVE E DIECI"], "OROLOGIO 9:20"),
    scrivi(1, "cifre", clk(8, 15) + "SCRIVI L'ORA CON I NUMERI.", cifre(8, 15), "ES. 5:20", "OROLOGIO 8:15 IN CIFRE"),
    scrivi(1, "cifre", clk(4, 40) + "SCRIVI L'ORA CON I NUMERI.", cifre(4, 40), "ES. 5:20", "OROLOGIO 4:40 IN CIFRE"),
    scrivi(1, "quarto", clk(10, 15) + "SCRIVI L'ORA IN PAROLE.", varianti(10, 15), "SONO LE…", "OROLOGIO 10:15 IN PAROLE"),
    # ---------------- AVANZATO
    scelta(2, "24ore", CHE + "<br>" + digitale(16, 45, True), "SONO LE CINQUE MENO UN QUARTO DEL POMERIGGIO",
           ["SONO LE QUATTRO MENO UN QUARTO DEL POMERIGGIO", "SONO LE SEI MENO UN QUARTO DI MATTINA"], "DIGITALE 16:45"),
    scelta(2, "24ore", CHE + "<br>" + digitale(21, 30, True), "SONO LE NOVE E MEZZA DI SERA",
           ["SONO LE UNDICI E MEZZA DI SERA", "SONO LE NOVE E MEZZA DI MATTINA"], "DIGITALE 21:30"),
    scelta(2, "24ore", CHE + "<br>" + digitale(0, 0, True), "È MEZZANOTTE", ["È MEZZOGIORNO", "È L'UNA DI NOTTE"], "DIGITALE 00:00"),
    scrivi(2, "24ore", "SONO LE SETTE DI SERA.<br>SCRIVI L'ORA CON I NUMERI, COME SUL TELEFONO (24 ORE).",
           ["19:00", "19", "19 00", "19.00"], "ES. 15:00", "SETTE DI SERA → 19:00"),
    scrivi(2, "24ore", "SONO LE DUE E UN QUARTO DEL POMERIGGIO.<br>SCRIVI L'ORA CON I NUMERI (24 ORE).",
           ["14:15", "14 15", "14.15"], "ES. 15:00", "DUE E UN QUARTO POMERIGGIO → 14:15"),
    scelta(2, "acheora", "IL TRENO PER LECCE PARTE ALLE <b>18:20</b>.<br>A CHE ORA PARTE IL TRENO?",
           "ALLE SEI E VENTI DI SERA", ["ALLE OTTO E VENTI DI SERA", "ALLE SEI MENO VENTI DI SERA"], "TRENO 18:20"),
    scelta(2, "acheora", "L'UFFICIO POSTALE È APERTO <b>DALLE 8:20 ALLE 13:35</b>.<br>SONO LE DUE DEL POMERIGGIO. L'UFFICIO È APERTO?",
           "NO, È CHIUSO", ["SÌ, È APERTO"], "POSTA 8:20-13:35, ORE 14"),
    scelta(2, "acheora", "AMIR LAVORA <b>DALLE 7:00 ALLE 15:00</b>.<br>QUANTE ORE LAVORA?",
           "OTTO ORE", ["SETTE ORE", "NOVE ORE"], "LAVORO 7-15: QUANTE ORE"),
    scrivi(2, "minuti", clk(7, 40) + "SCRIVI L'ORA IN PAROLE.", varianti(7, 40) + varianti(19, 40), "SONO LE…", "OROLOGIO 7:40 IN PAROLE"),
]

TEST = ("orologio/test.html", {
    "title": "TEST: L'OROLOGIO",
    "sub": "RISPONDI A UNA DOMANDA ALLA VOLTA. CON DUE RISPOSTE GIUSTE DI FILA SALI DI GRADINO. "
           "SE SBAGLI, NIENTE PAURA: LA DOMANDA DOPO È PIÙ FACILE. ALLA FINE VEDI COSA SAI FARE BENE.",
    "store": "test-orologio", "upper": True, "n": 12,
    "livelli": ["BASE", "MEDIO", "AVANZATO"],
    "temi": TEMI, "items": ITEMS,
    "dopo": "VUOI ALLENARTI ANCORA? PROVA I <a href=\"giochi.html\">GIOCHI CON L'OROLOGIO</a>.",
})
