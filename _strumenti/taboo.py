"""Gioco di classe «Taboo al contrario» (Erila, 2026-11-30): alla fine di ogni manuale (Senza frontiere Alfa, A2, B1).
Ogni carta ha un argomento; la squadra (o la coppia) deve dire le 8 parole nascoste sulla carta. 1 punto per parola.
Ogni parola è una stringa; con «|» si aggiungono i sinonimi accettati (si mostra la prima).
Uso: python3 _strumenti/taboo.py && python3 _strumenti/favicon.py → taboo/alfa.html, taboo/a2.html, taboo/b1.html (motore: comune/taboo.js + comune/taboo.css)"""
import html, json, os

RADICE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
os.chdir(RADICE)

# (cartella unità, nome unità, [(argomento, immagine, "p1, p2, …")])
ALFA = [
 ("alfa-ciao-io-sono", "Ciao, io sono", [
   ("SALUTARE", "alfa1-classe.jpg", "CIAO, BUONGIORNO, BUONASERA, ARRIVEDERCI, SALVE, PIACERE, GRAZIE, PREGO"),
   ("I MIEI DATI", "alfa1-cartellino.jpg", "NOME, COGNOME, ETÀ, PAESE, INDIRIZZO, TELEFONO|NUMERO DI TELEFONO|CELLULARE, NAZIONALITÀ, EMAIL|MAIL")]),
 ("alfa-vado-al-corso", "Vado al corso", [
   ("LA SCUOLA", "alfa2-scuola.jpg", "INSEGNANTE|MAESTRA|MAESTRO|PROFESSORE|PROFESSORESSA, STUDENTE|STUDENTESSA, CLASSE|AULA, LAVAGNA, BANCO, SEDIA, LIBRO, LEZIONE"),
   ("NELLO ZAINO", "alfa2-scuola.jpg", "PENNA, MATITA, GOMMA, QUADERNO, RIGHELLO, FORBICI, COLLA, TEMPERINO")]),
 ("alfa-la-mia-giornata", "La mia giornata", [
   ("LA MATTINA", "alfa3-giornata.jpg", "SVEGLIA|SVEGLIARSI|MI SVEGLIO, COLAZIONE, CAFFÈ, DOCCIA, LAVARSI|MI LAVO, VESTIRSI|MI VESTO, AUTOBUS, LAVORO|LAVORARE"),
   ("LE ORE DEL GIORNO", "alfa3-giornata.jpg", "MATTINA, MEZZOGIORNO, POMERIGGIO, SERA, NOTTE, PRANZO, CENA, OROLOGIO|ORA|ORE")]),
 ("alfa-mi-descrivo", "Mi descrivo", [
   ("COME SONO?", "alfa4-vestiti.jpg", "ALTO, BASSO, MAGRO, GRASSO|ROBUSTO, GIOVANE, ANZIANO|VECCHIO, CAPELLI, OCCHI"),
   ("I VESTITI", "alfa4-vestiti.jpg", "MAGLIETTA, PANTALONI, GONNA, GIACCA, SCARPE, CAMICIA, MAGLIONE, CAPPOTTO|GIUBBOTTO|GIUBBINO")]),
 ("alfa-le-mie-emozioni", "Le mie emozioni", [
   ("COME STAI?", "alfa5-emozioni.jpg", "FELICE|CONTENTO, TRISTE, ARRABBIATO, STANCO, PAURA, NERVOSO, CALMO|TRANQUILLO, PREOCCUPATO"),
   ("CHE TEMPO FA?", "alfa5-fermata.jpg", "SOLE, PIOGGIA|PIOVE, VENTO, FREDDO, CALDO, NUVOLE|NUVOLOSO, NEVE, OMBRELLO")]),
 ("alfa-la-mia-salute", "La mia salute", [
   ("IL CORPO", "alfa6-medico.jpg", "TESTA, BRACCIO, MANO, GAMBA, PIEDE, PANCIA, SCHIENA, OCCHIO"),
   ("DAL MEDICO", "alfa6-medico.jpg", "MEDICO|DOTTORE|DOTTORESSA, FEBBRE, TOSSE, MEDICINA|MEDICINE, RICETTA, FARMACIA, DOLORE|MALE, TESSERA SANITARIA|TESSERA")]),
 ("alfa-la-mia-casa", "La mia casa", [
   ("LE STANZE", "alfa7-casa.jpg", "CUCINA, CAMERA|CAMERA DA LETTO, BAGNO, SALOTTO|SOGGIORNO, BALCONE, CORRIDOIO, INGRESSO, CANTINA|GARAGE"),
   ("I MOBILI", "alfa7-casa.jpg", "LETTO, TAVOLO, SEDIA, DIVANO, ARMADIO, FRIGORIFERO|FRIGO, LAVATRICE, LAMPADA")]),
 ("alfa-cerco-casa", "Cerco casa", [
   ("L'AFFITTO", "alfa8-annuncio.jpg", "AFFITTO, ANNUNCIO, AGENZIA, PROPRIETARIO|PADRONE DI CASA, CONTRATTO, CAPARRA|DEPOSITO, BOLLETTE|BOLLETTA, CHIAVI|CHIAVE"),
   ("DOVE ABITO?", "alfa8-annuncio.jpg", "CITTÀ, QUARTIERE, VIA, PIAZZA, NUMERO|NUMERO CIVICO, CENTRO, PERIFERIA, VICINI|VICINO DI CASA")]),
 ("alfa-mi-scusi-dove", "Mi scusi, dov'è…?", [
   ("DOVE?", "alfa9-piazza.jpg", "DESTRA|A DESTRA, SINISTRA|A SINISTRA, DRITTO, VICINO, LONTANO, DAVANTI, DIETRO, ACCANTO|DI FIANCO"),
   ("IN PIAZZA", "alfa9-piazza.jpg", "CHIESA, BAR, FARMACIA, BANCA, POSTA|UFFICIO POSTALE, NEGOZIO, FONTANA, PANCHINA")]),
 ("alfa-in-giro-per-la-citta", "In giro per la città", [
   ("I MEZZI DI TRASPORTO", "alfa10-autobus.jpg", "AUTOBUS|BUS, TRENO, MACCHINA|AUTO|AUTOMOBILE, BICICLETTA|BICI, TAXI, METRO|METROPOLITANA, MOTO|MOTORINO|SCOOTER, AEREO"),
   ("IN AUTOBUS", "alfa10-autobus.jpg", "FERMATA, BIGLIETTO, AUTISTA, ORARIO, SALIRE, SCENDERE, POSTO, RITARDO")]),
 ("alfa-faccio-la-spesa", "Faccio la spesa", [
   ("FRUTTA E VERDURA", "alfa11-mercato.jpg", "MELA, ARANCIA, BANANA, POMODORO, PATATA, CIPOLLA, INSALATA, LIMONE"),
   ("AL SUPERMERCATO", "alfa11-mercato.jpg", "PANE, LATTE, PASTA, RISO, ACQUA, OLIO, CARNE, FORMAGGIO")]),
 ("alfa-cerco-lavoro", "Cerco lavoro", [
   ("CERCO LAVORO", "alfa12-impiego.jpg", "CURRICULUM|CV, COLLOQUIO, ANNUNCIO, CENTRO PER L'IMPIEGO|CENTRO IMPIEGO, CONTRATTO, ORARIO, STIPENDIO|SOLDI, ESPERIENZA"),
   ("I DOCUMENTI", "alfa12-impiego.jpg", "PERMESSO DI SOGGIORNO|PERMESSO, CARTA D'IDENTITÀ|CARTA IDENTITÀ|CIE, PASSAPORTO, CODICE FISCALE, RESIDENZA, MODULO, FOTO|FOTOGRAFIA, FIRMA")]),
 ("alfa-quale-lavoro", "Quale lavoro?", [
   ("I LAVORI", "alfa13-mestieri.jpg", "CUOCO, MURATORE, CAMERIERE, BADANTE, MECCANICO, PARRUCCHIERE, AUTISTA, CONTADINO|AGRICOLTORE|BRACCIANTE"),
   ("DOVE LAVORI?", "alfa13-mestieri.jpg", "RISTORANTE, CANTIERE, NEGOZIO, OFFICINA, CAMPAGNA, FABBRICA, OSPEDALE, UFFICIO")]),
 ("alfa-cosa-fai-domani", "Cosa fai domani?", [
   ("IL TEMPO LIBERO", "alfa14-tempo-libero.jpg", "CALCIO, MUSICA, CINEMA, PASSEGGIATA|PASSEGGIARE, MARE, AMICI, TELEVISIONE|TV, LEGGERE|LIBRO"),
   ("I GIORNI", "alfa14-tempo-libero.jpg", "LUNEDÌ, MARTEDÌ, MERCOLEDÌ, GIOVEDÌ, VENERDÌ, SABATO, DOMENICA, SETTIMANA|FINE SETTIMANA|WEEKEND")]),
]

A2 = [
 ("a2-la-salute", "La salute", [
   ("Il corpo", "a2-salute-corpo.jpg", "testa, collo, spalla, schiena, stomaco|pancia, ginocchio, gola, dente|denti"),
   ("Dal medico di base", "a2-salute-medico.jpg", "ricetta, visita, sintomo|sintomi, febbre, tosse, analisi, pressione, prenotazione|prenotare|appuntamento")]),
 ("a2-la-convivenza", "La convivenza", [
   ("Il condominio", "a2-convivenza-vicine.jpg", "vicino|vicini|vicina, scale, ascensore, amministratore, portone, cortile, rumore, regolamento|regole"),
   ("Le faccende di casa", "a2-convivenza-vicine.jpg", "pulire|pulizie, lavare, stirare, cucinare, spazzare|scopa, spazzatura|rifiuti|immondizia, bucato|lavatrice, piatti")]),
 ("a2-il-tempo", "Il tempo", [
   ("Che tempo fa?", "a2-tempo-meteo.jpg", "sole, pioggia|piove, vento, nuvoloso|nuvole, neve, temporale, nebbia, temperatura|gradi"),
   ("Le stagioni", "a2-tempo-meteo.jpg", "primavera, estate, autunno, inverno, caldo, freddo, fiori|fiore, foglie|foglia")]),
 ("a2-il-lavoro", "Il lavoro", [
   ("Il colloquio di lavoro", "a2-lavoro-colloquio.jpg", "candidato, esperienza, curriculum|cv, referenze, datore di lavoro|titolare|capo, periodo di prova|prova, disponibilità, competenze"),
   ("Il contratto", "a2-lavoro-colloquio.jpg", "stipendio, ferie, orario, straordinari, tempo determinato|determinato, tempo indeterminato|indeterminato, malattia, busta paga")]),
 ("a2-la-mia-storia", "La mia storia", [
   ("Mestieri e luoghi di lavoro", "a2-storia.jpg", "badante|assistente familiare, muratore, cuoco, cameriere, cantiere, ristorante, fabbrica, campagna"),
   ("Ho lasciato il mio Paese", "a2-storia.jpg", "partire|partenza, viaggio, valigia, famiglia, nostalgia, aereo|nave|barca, salutare|saluti, ricordo|ricordi")]),
 ("a2-racconti", "Racconti", [
   ("Furti, scippi e truffe", "a2-racconti.jpg", "ladro, furto, scippo, truffa, borsa, portafoglio, polizia|carabinieri, denuncia"),
   ("Nasce un bambino", "a2-racconti.jpg", "parto, ospedale, madre|mamma, padre|papà, comune, nome, certificato di nascita|certificato|dichiarazione di nascita, pediatra")]),
 ("a2-come-eravamo", "Come eravamo", [
   ("Gli elettrodomestici", "a2-album.jpg", "frigorifero|frigo, lavatrice, lavastoviglie, forno, microonde, aspirapolvere, ferro da stiro|ferro, televisione|tv|televisore"),
   ("Quando ero piccolo", "a2-album.jpg", "giocare|gioco, scuola, nonno|nonni|nonna, amici|amico, pallone|calcio, paese|villaggio, fratelli|fratello, favole|favola")]),
 ("a2-cambiare-vita", "Cambiare vita", [
   ("Le parole della migrazione", "a2-bivio.jpg", "migrante|immigrato, rifugiato, asilo, permesso di soggiorno|permesso, accoglienza, integrazione, sbarco, mediatore culturale|mediatore"),
   ("Una nuova vita in Italia", "a2-bivio.jpg", "residenza, codice fiscale, tessera sanitaria, conto corrente|conto|banca, affitto, corso di italiano|corso, lavoro, amici|amico")]),
 ("a2-i-desideri", "I desideri", [
   ("Il ricongiungimento familiare", "a2-ricongiungimento.jpg", "moglie, marito, figli|figlio|figlia, nulla osta, prefettura, visto, ambasciata|consolato, alloggio|casa"),
   ("Le feste in Italia", "a2-ricongiungimento.jpg", "Natale, Pasqua, Capodanno, Carnevale, Ferragosto, regalo|regali, panettone, albero|albero di Natale")]),
 ("a2-i-progetti", "I progetti", [
   ("Il volontariato", "a2-volontari.jpg", "associazione, volontario|volontari, aiutare|aiuto, gratis|gratuito, tempo libero, anziani, bambini, solidarietà"),
   ("Progetti per il futuro", "a2-volontari.jpg", "diploma, patente, lavoro, casa, matrimonio|sposarsi, figli|bambini, risparmiare|risparmi|soldi, negozio|aprire un negozio")]),
 ("a2-la-tecnologia", "La tecnologia", [
   ("Il computer", "a2-tecnologia.jpg", "tastiera, mouse, schermo|monitor, stampante, file, cartella, password, chiavetta|usb|chiavetta usb"),
   ("Internet", "a2-tecnologia.jpg", "sito, email|mail|posta elettronica, scaricare, wifi|wi-fi, social|social network, app|applicazione, motore di ricerca|google, cliccare|clic|click")]),
 ("a2-l-ambiente", "L'ambiente", [
   ("La raccolta differenziata", "a2-spiaggia-pulita.jpg", "plastica, carta, vetro, organico|umido, indifferenziato|indifferenziata, bidone|bidoni|cassonetto, lattine|alluminio|metallo, riciclare|riciclo"),
   ("La natura", "a2-spiaggia-pulita.jpg", "mare, spiaggia, albero|alberi, bosco, aria, acqua, animali|animale, inquinamento")]),
]

B1 = [
 ("b1-cittadinanza", "La cittadinanza italiana", [
   ("La burocrazia digitale", "b1-cittadinanza-patronato.jpg", "SPID, PEC, firma digitale, credenziali|password, modulo, domanda|richiesta, portale|sito, patronato"),
   ("Diventare cittadino italiano", "b1-cittadinanza-patronato.jpg", "cittadinanza, giuramento, residenza, requisiti, prefettura, reddito, decreto, passaporto")]),
 ("b1-esame-cittadinanza", "Esame B1 per la cittadinanza", [
   ("L'esame di italiano", "b1-esame-iscrizione.jpg", "certificato|certificazione, iscrizione, prova scritta|scritto, prova orale|orale, ascolto, lettura, punteggio|punti, ente certificatore|ente"),
   ("I pagamenti elettronici", "b1-esame-iscrizione.jpg", "bancomat, carta di credito, contactless, POS, bonifico, app, prepagata|carta prepagata, PIN")]),
 ("b1-mondo-digitale", "Il mondo digitale", [
   ("Il servizio clienti", "b1-digitale-videochiamata.jpg", "operatore, reclamo, bolletta, contratto, numero verde, attesa, guasto, assistenza"),
   ("La videochiamata", "b1-digitale-videochiamata.jpg", "telecamera|webcam|videocamera, microfono, connessione|rete, schermo, audio, collegarsi|connettersi, link, chat")]),
 ("b1-la-denuncia", "La denuncia", [
   ("Al commissariato", "b1-denuncia-commissariato.jpg", "denuncia, querela, agente|poliziotto, testimone, furto, vittima, verbale, documento d'identità|documento"),
   ("Messaggi ed emoji", "b1-denuncia-commissariato.jpg", "messaggio, emoji|faccina, vocale|messaggio vocale, gruppo, notifica, inoltrare, rispondere, stato")]),
 ("b1-mediatrice", "Sono una mediatrice culturale", [
   ("La sanità e il reclamo", "b1-mediatrice.jpg", "ASL, pronto soccorso, ticket, ricovero, URP, reclamo, specialista, lista d'attesa|attesa"),
   ("Il permesso di soggiorno", "b1-mediatrice.jpg", "lavoro, famiglia|motivi familiari, studio, asilo, protezione, rinnovo, scadenza, questura")]),
 ("b1-trasferirsi", "Trasferirsi per lavoro", [
   ("Il trasferimento", "b1-trasloco.jpg", "trasloco, sede|nuova sede, richiesta, azienda, responsabile, motivazione, città, colleghi|collega"),
   ("Comprare online", "b1-trasloco.jpg", "carrello, ordine, spedizione, consegna, reso, recensione, pacco, corriere")]),
 ("b1-elettricista", "Lavoro come elettricista", [
   ("I dispositivi di sicurezza", "b1-elettricista.jpg", "casco, guanti, scarpe antinfortunistiche|scarpe, occhiali, imbracatura, gilet|giubbotto, cuffie|tappi, mascherina"),
   ("Un incidente sul lavoro", "b1-elettricista.jpg", "infortunio, INAIL, caduta|cadere, ambulanza, ospedale, prognosi, datore di lavoro, sindacato")]),
 ("b1-diritti-lavoro", "I diritti sul lavoro", [
   ("I sindacati", "b1-manifestazione.jpg", "sciopero, manifestazione, delegato, contratto collettivo|contratto, tessera, diritti, salario|stipendio, iscriversi|iscrizione"),
   ("I dati e le statistiche", "b1-manifestazione.jpg", "percentuale, grafico, aumento, diminuzione, media, dati, sondaggio, tabella")]),
 ("b1-studiando", "Studiando si impara", [
   ("La scuola per adulti", "b1-classe-serale.jpg", "CPIA, corso serale|serale, diploma, licenza media, compiti, verifica|esame, insegnante|professore|docente, orario"),
   ("Studiare bene", "b1-classe-serale.jpg", "appunti, ripassare|ripasso, dizionario|vocabolario, memorizzare, concentrarsi|concentrazione, sottolineare, riassunto, esercizi|esercizio")]),
 ("b1-scuola-famiglia", "Scuola e famiglia", [
   ("La scuola in Italia", "b1-colloquio.jpg", "asilo nido|nido, scuola dell'infanzia|scuola materna|materna, scuola primaria|primaria|elementari, scuola media|media|secondaria di primo grado, scuola superiore|superiori, università, obbligo scolastico|obbligo, iscrizione"),
   ("Il colloquio con gli insegnanti", "b1-colloquio.jpg", "pagella|scheda di valutazione, voto|voti, registro elettronico|registro, genitori, comportamento, competenze, assenze|assenza, giudizio")]),
 ("b1-scuola-superiore", "La scuola superiore", [
   ("I tipi di scuola superiore", "b1-scelta-scuola.jpg", "liceo, istituto tecnico|tecnico, istituto professionale|professionale, indirizzo, materie, maturità|esame di stato, orientamento, stage|tirocinio"),
   ("Le materie", "b1-scelta-scuola.jpg", "matematica, italiano, storia, inglese, scienze, geografia, informatica, educazione fisica|ginnastica")]),
 ("b1-libri-viaggi", "Libri e viaggi", [
   ("In biblioteca", "b1-biblioteca.jpg", "prestito, tessera, scaffale, romanzo, autore|scrittore, poesia, giallo, restituire"),
   ("In partenza", "b1-biblioteca.jpg", "valigia, biglietto, stazione, aeroporto, prenotazione, passaporto, check-in, bagaglio")]),
]

LIVELLI = {
 "alfa": ("Senza frontiere · Alfabetizzazione", "ALFA", ALFA, "../#alfa-percorso", True),
 "a2": ("Nuovo Senza frontiere 2 · A2", "A2", A2, "../#a2-vivere-insieme", False),
 "b1": ("Nuovo Senza frontiere 3 · B1", "B1", B1, "../#b1-cittadini", False),
}

ICONE = """<link rel="icon" href="/favicon.ico" sizes="any">
<link rel="icon" href="/icone/favicon-64.png" type="image/png" sizes="64x64">
<link rel="apple-touch-icon" href="/icone/apple-touch-icon.png">
<link rel="manifest" href="/icone/manifest.webmanifest">
<meta name="theme-color" content="#1f8a4c">
<meta name="apple-mobile-web-app-title" content="Autoapprendimento">
<meta property="og:site_name" content="Autoapprendimento · Italiano L2 ETNIE">
<meta property="og:image" content="https://italianol2sai.github.io/icone/condividi.png">"""

PAGINA = """<!doctype html>
<html lang="it">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>%(titolo)s</title>
<link href="https://fonts.googleapis.com/css2?family=Atkinson+Hyperlegible:wght@400;700&display=swap" rel="stylesheet">
<link rel="stylesheet" href="../comune/taboo.css">
</head>
<body class="%(classe)s">
<div class="t-wrap" id="app"></div>
<script>window.TABOO = %(dati)s;</script>
<script src="../comune/condividi.js"></script>
<script src="../comune/taboo.js"></script>
</body>
</html>
"""

os.makedirs("taboo", exist_ok=True)
for liv, (libro, sigla, unita, indietro, maiusc) in LIVELLI.items():
    carte = []
    for i, (cart, nome, cc) in enumerate(unita, 1):
        assert os.path.isdir(cart), cart
        for arg, img, parole in cc:
            p = [x.strip() for x in parole.split(",")]
            assert len(p) == 8, (arg, len(p))
            assert os.path.exists("%s/img/%s" % (cart, img)), img
            carte.append({"u": i, "t": arg, "img": "../%s/img/%s" % (cart, img), "p": p})
    titolo = "Taboo al contrario · " + libro
    dati = {"livello": liv, "maiuscolo": maiusc, "libro": libro, "sigla": sigla, "indietro": indietro,
            "unita": [n for _, n, _ in unita], "carte": carte}
    open("taboo/%s.html" % liv, "w", encoding="utf-8").write(PAGINA % {
        "titolo": html.escape(titolo.upper() if maiusc else titolo), "icone": ICONE, "classe": "maiusc" if maiusc else "",
        "dati": json.dumps(dati, ensure_ascii=False)})
    print("taboo/%s.html: %d carte" % (liv, len(carte)))
