"""Pagine per gli obiettivi dei sillabi dell'Area docenti che non avevano ancora materiali (2026-11-30,
Erila: «aggiungi attività e teoria per ciò che non abbiamo ancora in base ai sillabi e programmi»).
Ogni pagina = teoria pratica («La regola») + esercizi. A0 in STAMPATELLO MAIUSCOLO, dal B1 in su minuscolo.
Testi scritti per il sito. Rigenera con `python3 _strumenti/genera.py` (le pagine sono in PAGINE)."""
from unita_drive import vf, scegli, menu, scrivi, ordina, libero
from teoria import tab, es


def pagina(icona, titolo, livello, sections, upper=False):
    return {"title": "%s %s · %s" % (icona, titolo, livello), "store": "sil-" + titolo.lower().replace(" ", "-")[:20],
            "upper": upper, "sections": sections}


P = {}

# ================================================================ A0 (Pre-A1) · ALSILMA livello 3
P["grammatica/vocabolario"] = ("A0", pagina("📖", "CERCO NEL VOCABOLARIO", "A0", [
  {"part": "L'ORDINE DELLE LETTERE", "teoria":
     "NEL VOCABOLARIO E NELL'ELENCO DEI NOMI LE PAROLE SONO IN <b>ORDINE ALFABETICO</b>: A B C D E F G H I L M N O P Q R S T U V Z." +
     es("PRIMA CASA, POI DOTTORE, POI MELA.") +
     "<br>SE LA PRIMA LETTERA È UGUALE, GUARDO LA <b>SECONDA</b>: BANCA → BENE → BIRRA." +
     es("PANE → PASTA: GUARDO LA TERZA LETTERA (N → S).")},
  menu(["PRIMA", "DOPO"],
       [("1. CASA VIENE ___ DI LATTE.", "PRIMA"), ("2. ZUCCHERO VIENE ___ DI MELA.", "DOPO"), ("3. ACQUA VIENE ___ DI BUS.", "PRIMA"),
        ("4. TRENO VIENE ___ DI SCUOLA.", "DOPO"), ("5. BENE VIENE ___ DI BANCA.", "DOPO"), ("6. PANE VIENE ___ DI PASTA.", "PRIMA")],
       "1 · PRIMA O DOPO?", "1 · PRIMA O DOPO", "e1", cons="GUARDA LA PRIMA LETTERA. SE È UGUALE, GUARDA LA SECONDA."),
  ordina(["ACQUA", "BAGNO", "CASA", "LAVORO", "SCUOLA", "TRENO"], "2 · METTI IN ORDINE ALFABETICO", "2 · ORDINE", "e2"),
  ordina(["MAMMA", "MANO", "MELA", "MESE", "MOGLIE", "MURO"], "3 · ORDINE: LA PRIMA LETTERA È UGUALE (M)", "3 · STESSA LETTERA", "e3",
         cons="LA PRIMA LETTERA È SEMPRE M: GUARDA LA SECONDA E LA TERZA."),
  {"part": "LEGGERE UN INDICE E UN VOCABOLARIO", "teoria":
     "L'<b>INDICE</b> È ALL'INIZIO O ALLA FINE DEL LIBRO: DICE A CHE <b>PAGINA</b> È OGNI ARGOMENTO." +
     tab(("UNITÀ 1 · CIAO!", "PAGINA 4"), ("UNITÀ 2 · LA FAMIGLIA", "PAGINA 12"), ("UNITÀ 3 · LA CASA", "PAGINA 20"), ("UNITÀ 4 · AL LAVORO", "PAGINA 28")) +
     "NEL <b>VOCABOLARIO</b> TROVO LA PAROLA E IL SUO SIGNIFICATO. SUL TELEFONO SCRIVO LA PAROLA NELLA RICERCA." +
     es("LEGGO PRIMA TUTTA LA FRASE (LETTURA GLOBALE), POI LE PAROLE CHE NON CONOSCO (LETTURA ANALITICA).")},
  scegli([("1. GUARDA L'INDICE: A CHE PAGINA È «LA CASA»?", ["4", "12", "20"], "20"),
          ("2. A CHE PAGINA È «LA FAMIGLIA»?", ["12", "20", "28"], "12"),
          ("3. A PAGINA 28 C'È…", ["CIAO!", "AL LAVORO", "LA CASA"], "AL LAVORO"),
          ("4. NON CONOSCO LA PAROLA «AFFITTO». DOVE CERCO?", ["NEL VOCABOLARIO", "NELL'OROLOGIO", "NEL CALENDARIO"], "NEL VOCABOLARIO"),
          ("5. NEL VOCABOLARIO «FARMACIA» È PRIMA O DOPO «DOTTORE»?", ["PRIMA", "DOPO"], "DOPO")],
         "4 · L'INDICE E IL VOCABOLARIO", "4 · INDICE", "e4"),
], upper=True))

# ================================================================ B1
P["avanzato/b1-verbi-preposizioni"] = ("B1", pagina("🔗", "Verbi + preposizione: penso di, comincio a", "B1", [
  {"part": "Verbo + di / a + infinito", "teoria":
     "molti verbi vogliono una preposizione prima dell'infinito. Non c'è una regola: si imparano a gruppi." +
     tab(("+ <b>di</b>", "decidere, cercare, finire, smettere, pensare, sperare, credere, ricordarsi, dimenticare, avere paura, avere bisogno"),
         ("+ <b>a</b>", "cominciare, iniziare, continuare, imparare, riuscire, aiutare, abituarsi, prepararsi, provare"),
         ("<b>senza</b> preposizione", "volere, potere, dovere, sapere, preferire, piacere, bisognare")) +
     es("Ho deciso <b>di</b> cambiare casa. Ho cominciato <b>a</b> lavorare in un hotel. Voglio studiare.")},
  menu(["di", "a", "—"],
       [("1. Ho smesso ___ fumare due anni fa.", "di"), ("2. Mio figlio sta imparando ___ nuotare.", "a"), ("3. Non riesco ___ dormire con questo caldo.", "a"),
        ("4. Spero ___ trovare un lavoro vicino a casa.", "di"), ("5. Preferisco ___ prendere l'autobus.", "—"), ("6. Ricordati ___ portare il permesso di soggiorno!", "di"),
        ("7. Mi aiuti ___ compilare il modulo?", "a"), ("8. Ho bisogno ___ parlare con l'assistente sociale.", "di")],
       "1 · Di, a o niente?", "1 · Di o a", "e1", cons="— = nessuna preposizione."),
  {"part": "Verbo + preposizione + nome", "teoria":
     tab(("parlare <b>di</b> / pensare <b>a</b>", "Parliamo del contratto. Penso sempre alla mia famiglia."),
         ("dipendere <b>da</b> / fidarsi <b>di</b>", "Dipende dal tempo. Mi fido di te."),
         ("partecipare <b>a</b> / iscriversi <b>a</b>", "Partecipo al corso. Mi sono iscritta all'università."),
         ("occuparsi <b>di</b> / innamorarsi <b>di</b>", "Mi occupo dei bambini. Si è innamorato di Sara."),
         ("credere <b>a / in</b>", "Credo alle sue parole. Credo in Dio.")) +
     "attenzione: la preposizione si unisce all'articolo (di + il = <b>del</b>, a + la = <b>alla</b>)."},
  scrivi([("1. Domani partecipo ___ riunione di condominio.", ["alla"]), ("2. Il prezzo dipende ___ numero di ore.", ["dal"]),
          ("3. Ieri abbiamo parlato ___ problemi del quartiere.", ["dei"]), ("4. Nel negozio mi occupo ___ cassa.", ["della"]),
          ("5. Mi sono iscritto ___ corso di italiano B1.", ["al"]), ("6. Non pensare ___ esame: rilassati!", ["all'", "all"])],
         "2 · Scrivi la preposizione articolata", "2 · Preposizioni", "e2"),
  scegli([("1. Gli ho chiesto ___ aspettarmi.", ["di", "a", "da"], "di"), ("2. Ci siamo abituati ___ vivere in Italia.", ["a", "di", "per"], "a"),
          ("3. Hai paura ___ sbagliare?", ["di", "a", "da"], "di"), ("4. Prova ___ chiamare più tardi.", ["a", "di", "da"], "a"),
          ("5. Hanno finito ___ mangiare alle nove.", ["di", "a", "da"], "di")], "3 · Scegli", "3 · Scegli", "e3"),
  libero("e4", 4, "I tuoi progetti", "Scrivi 4 frasi sui tuoi progetti con: ho deciso di…, sto imparando a…, spero di…, non riesco a…", ["Le frasi"], rows=5),
]))

P["avanzato/b1-potremo-potremmo"] = ("B1", pagina("🎵", "Potremo o potremmo? Suoni e intonazione", "B1", [
  {"part": "Futuro o condizionale?", "teoria":
     "nella 1ª persona plurale cambia <b>una sola lettera</b>: con <b>mm</b> doppia è il condizionale." +
     tab(("futuro (sicuro, domani)", "potremo · andremo · saremo · faremo"), ("condizionale (desiderio, consiglio, ipotesi)", "potremmo · andremmo · saremmo · faremmo"),
         head=("", "noi")) +
     "attenzione anche a io e loro: farò / farei, andranno / andrebbero." +
     es("Domani <b>potremo</b> uscire: non piove. — Se avessimo tempo, <b>potremmo</b> uscire.")},
  menu(["potremo", "potremmo"],
       [("1. Quando avremo i documenti, ___ affittare una casa.", "potremo"), ("2. ___ fare una pausa? Sono stanca.", "potremmo"),
        ("3. Se il negozio fosse aperto, ___ comprare il pane.", "potremmo"), ("4. Sabato ___ finalmente riposare.", "potremo")],
       "1 · Futuro o condizionale?", "1 · Potremo/potremmo", "e1"),
  scrivi([("1. (andare, noi, futuro) L'anno prossimo ___ in Francia.", ["andremo"]), ("2. (andare, noi, condizionale) ___ volentieri, ma lavoriamo.", ["andremmo"]),
          ("3. (essere, noi, futuro) Domani ___ a Bari.", ["saremo"]), ("4. (fare, noi, condizionale) Al tuo posto ___ domanda.", ["faremmo"])],
         "2 · Scrivi: una m o due?", "2 · Scrivi", "e2", w="m"),
  {"part": "L'intonazione", "teoria":
     "la stessa frase cambia significato con la voce e con la punteggiatura:" +
     tab(("domanda", "la voce sale alla fine", "Vieni domani?"), ("ordine", "voce decisa, scende", "Vieni domani!"),
         ("richiesta gentile", "voce morbida + condizionale", "Potresti venire domani?"), ("consiglio", "voce calma", "Dovresti venire domani."),
         ("sorpresa / stato d'animo", "voce alta, lunga", "Vieni domani?! Che bello!")) +
     "nella scrittura l'intonazione si vede con <b>? ! …</b>"},
  scegli([("1. «Chiudi la porta!» è…", ["un ordine", "una domanda", "un consiglio"], "un ordine"),
          ("2. «Mi passeresti il sale?» è…", ["una richiesta gentile", "un ordine", "una sorpresa"], "una richiesta gentile"),
          ("3. «Dovresti riposare di più.» è…", ["un consiglio", "un ordine", "una domanda"], "un consiglio"),
          ("4. «Hai vinto?! Davvero?!» esprime…", ["sorpresa", "un consiglio", "una richiesta"], "sorpresa"),
          ("5. «Arrivi alle otto?» – la voce alla fine…", ["sale", "scende"], "sale")], "3 · Che cosa esprime?", "3 · Intonazione", "e3"),
]))

P["avanzato/b1-congiuntivo-concessive"] = ("B1", pagina("🌉", "Sebbene, nonostante, purché · Se potessi…", "B1", [
  {"part": "Le congiunzioni con il congiuntivo", "teoria":
     tab(("<b>sebbene, benché, nonostante</b>", "anche se (concessione)", "Nonostante <b>piova</b>, vado al corso."),
         ("<b>purché, a condizione che</b>", "solo se (condizione)", "Ti presto la bici, purché me la <b>riporti</b> stasera."),
         ("<b>prima che, senza che</b>", "", "Esco prima che <b>arrivi</b> il traffico."),
         ("<b>affinché, perché</b> (= scopo)", "", "Parlo piano affinché tutti <b>capiscano</b>.")) +
     "attenzione: <b>anche se</b> vuole l'indicativo: Anche se <b>piove</b>, vado."},
  scrivi([("1. Sebbene (essere) ___ stanca, Amina studia ogni sera.", ["sia"]), ("2. Puoi usare la cucina, purché poi la (pulire) ___.", ["pulisca"]),
          ("3. Nonostante (avere) ___ poco tempo, fanno volontariato.", ["abbiano"]), ("4. Te lo spiego di nuovo affinché tu (capire) ___ bene.", ["capisca"]),
          ("5. Anche se (fare) ___ freddo, usciamo.", ["fa"])], "1 · Scrivi il verbo", "1 · Congiunzioni", "e1", w="m"),
  {"part": "Il congiuntivo imperfetto e il periodo ipotetico (II tipo)", "teoria":
     "<b>se</b> + congiuntivo imperfetto → condizionale presente: un'ipotesi possibile ma poco probabile, o impossibile." +
     tab(("-are", "parl<b>assi</b>, parl<b>assi</b>, parl<b>asse</b>, parl<b>assimo</b>, parl<b>aste</b>, parl<b>assero</b>"),
         ("-ere", "prend<b>essi</b>, prend<b>esse</b>, prend<b>essimo</b>…"), ("-ire", "dorm<b>issi</b>, dorm<b>isse</b>, dorm<b>issimo</b>…"),
         ("essere", "fossi, fossi, fosse, fossimo, foste, fossero"), ("avere / fare / dare / stare", "avessi · facessi · dessi · stessi")) +
     es("Se <b>avessi</b> più soldi, <b>comprerei</b> una macchina. Se <b>fossi</b> in te, <b>chiamerei</b> il medico.") +
     "il congiuntivo imperfetto si usa anche dopo un verbo al passato: Pensavo che <b>fosse</b> facile."},
  scrivi([("1. Se (io, sapere) ___ guidare, lavorerei come autista.", ["sapessi"]), ("2. Se tu (venire) ___ con me, sarei più tranquilla.", ["venissi"]),
          ("3. Se noi (avere) ___ una casa più grande, inviteremmo tutti.", ["avessimo"]), ("4. Se (essere) ___ estate, andremmo al mare.", ["fosse"]),
          ("5. Credevo che loro (parlare) ___ spagnolo.", ["parlassero"])], "2 · Scrivi il congiuntivo imperfetto", "2 · Se + imperfetto", "e2", w="m"),
  menu(["vivrei", "vivrò"],
       [("1. Se vincessi alla lotteria, ___ vicino al mare.", "vivrei"), ("2. Quando andrò in pensione, ___ in campagna.", "vivrò"),
        ("3. Se potessi scegliere, ___ in una città piccola.", "vivrei")], "3 · Condizionale o futuro?", "3 · Ipotesi", "e3"),
  libero("e4", 4, "Se fossi…", "Completa con le tue idee: Se fossi il sindaco della mia città, … / Se parlassi perfettamente italiano, … / Sebbene sia difficile, …", ["Le frasi"], rows=5),
]))

# ================================================================ B2
P["avanzato/b2-sentimenti-carattere"] = ("B2", pagina("💞", "Sentimenti, carattere e nuove famiglie", "B2", [
  {"part": "Descrivere sensazioni e sentimenti", "teoria":
     tab(("positivi", "sollievo, gratitudine, entusiasmo, serenità, orgoglio, tenerezza"),
         ("negativi", "nostalgia, delusione, rabbia, imbarazzo, ansia, solitudine, gelosia"),
         ("espressioni", "mi sento a mio agio / fuori posto · ho un nodo alla gola · non sto più nella pelle · mi è caduto il mondo addosso")) +
     "per sfumare: <b>un po'</b> deluso, <b>piuttosto</b> agitato, <b>davvero</b> commosso." +
     es("Quando ho ricevuto il permesso ho provato un enorme sollievo.")},
  menu(["nostalgia", "sollievo", "imbarazzo", "gratitudine", "entusiasmo", "delusione"],
       [("1. Penso spesso al mio paese e alla mia famiglia: provo ___.", "nostalgia"), ("2. Il medico ha detto che non è niente di grave: che ___!", "sollievo"),
        ("3. Ho sbagliato nome davanti a tutti: che ___!", "imbarazzo"), ("4. Mi avete aiutato tanto: vi esprimo tutta la mia ___.", "gratitudine"),
        ("5. Comincio il nuovo lavoro con grande ___.", "entusiasmo"), ("6. Mi aspettavo di più da quel film: che ___.", "delusione")],
       "1 · Quale sentimento?", "1 · Sentimenti", "e1"),
  scegli([("1. «Non sto più nella pelle» significa…", ["sono impaziente e felice", "ho freddo", "sono malato"], "sono impaziente e felice"),
          ("2. «Mi sento fuori posto» significa…", ["non mi sento a mio agio", "sono in ritardo", "ho perso la strada"], "non mi sento a mio agio"),
          ("3. «Ho un nodo alla gola» significa…", ["sono commosso e non riesco a parlare", "ho mal di denti", "ho fame"], "sono commosso e non riesco a parlare")],
         "2 · Le espressioni", "2 · Espressioni", "e2"),
  {"part": "Carattere, professioni, studio, famiglie", "teoria":
     tab(("carattere", "affidabile, intraprendente, permaloso, testardo, generoso, riservato, socievole, puntiglioso"),
         ("lavoro", "mediatore culturale, operatore socio-sanitario, libero professionista, precario, tirocinante, imprenditrice"),
         ("scuola e università", "laurea triennale / magistrale, iscrizione, esame, tesi, borsa di studio, riconoscimento del titolo"),
         ("nuove famiglie", "famiglia allargata, convivenza, unione civile, genitore single, affido, ricongiungimento familiare")) +
     "contrari con i prefissi: affidabile ↔ <b>in</b>affidabile, onesto ↔ <b>dis</b>onesto, paziente ↔ <b>im</b>paziente."},
  scrivi([("1. Non cambia mai idea: è molto ___ (t…).", ["testardo", "testarda"]), ("2. Si offende per niente: è ___ (p…).", ["permaloso", "permalosa"]),
          ("3. Il contrario di paziente: ___.", ["impaziente"]), ("4. Il contrario di onesto: ___.", ["disonesto"]),
          ("5. Due persone che vivono insieme senza essere sposate: la ___.", ["convivenza"]), ("6. Per far venire in Italia i propri figli si chiede il ___ familiare.", ["ricongiungimento"]),
          ("7. Dopo tre anni di università si prende la laurea ___.", ["triennale"])], "3 · Scrivi la parola", "3 · Lessico", "e3", w="m"),
  libero("e4", 4, "Un ritratto", "Descrivi una persona importante per te (150 parole): carattere, lavoro o studi, la sua famiglia e che cosa provi per lei.", ["Il testo"], rows=8),
]))

P["avanzato/b2-mica-composte"] = ("B2", pagina("🚫", "Mica, neanche e le parole composte", "B2", [
  {"part": "Le negazioni forti", "teoria":
     tab(("<b>mica</b>", "rinforza il no (parlato)", "Non è <b>mica</b> facile! · <b>Mica</b> male, questo caffè."),
         ("<b>affatto / per niente</b>", "= assolutamente no", "Non sono <b>affatto</b> stanco. Non mi piace <b>per niente</b>."),
         ("<b>neanche, nemmeno, neppure</b>", "= anche no", "Non lo so <b>neanche</b> io. <b>Nemmeno</b> Luca è venuto."),
         ("<b>né… né</b>", "= non A e non B", "Non bevo <b>né</b> vino <b>né</b> birra.")) +
     "se la negazione va <b>prima</b> del verbo, non serve «non»: <b>Nessuno</b> è venuto. <b>Niente</b> mi stupisce."},
  menu(["mica", "affatto", "neanche", "né"],
       [("1. Non sono ___ arrabbiata, tranquillo.", "mica"), ("2. Non ho fame e ___ sete.", "neanche"),
        ("3. Non mi piacciono ___ i film horror ___ i gialli.", "né"), ("4. Il tuo piano non mi convince ___.", "affatto")],
       "1 · Scegli la negazione", "1 · Negazioni", "e1"),
  scegli([("1. ___ è venuto alla festa.", ["Nessuno", "Non nessuno", "Mica nessuno"], "Nessuno"),
          ("2. «Mica male!» significa…", ["è piuttosto buono", "è cattivo", "non lo so"], "è piuttosto buono"),
          ("3. Non lo sa ___ il direttore.", ["nemmeno", "anche", "pure"], "nemmeno")], "2 · Scegli", "2 · Nessuno, mica", "e2"),
  {"part": "Le parole composte", "teoria":
     tab(("verbo + nome", "apri + scatole = <b>apriscatole</b> · porta + chiavi = <b>portachiavi</b> · lava + stoviglie = <b>lavastoviglie</b>"),
         ("nome + nome", "capo + stazione = <b>capostazione</b> · cassa + forte = <b>cassaforte</b>"),
         ("aggettivo + nome", "franco + bollo = <b>francobollo</b> · alto + parlante = <b>altoparlante</b>")) +
     "il plurale: verbo + nome di solito <b>non cambia</b> (i portachiavi, gli apriscatole); gli altri cambiano alla fine (i francobolli, gli altoparlanti)."},
  scrivi([("1. Per tenere le chiavi: il ___.", ["portachiavi"]), ("2. Lava i piatti al posto tuo: la ___.", ["lavastoviglie"]),
          ("3. Asciuga i capelli: l'___.", ["asciugacapelli"]), ("4. Si mette sulla lettera: il ___.", ["francobollo"]),
          ("5. Il plurale di «il cavatappi»: i ___.", ["cavatappi"]), ("6. Il plurale di «l'altoparlante»: gli ___.", ["altoparlanti"])],
         "3 · Le parole composte", "3 · Composte", "e3", w="m"),
]))

# ================================================================ C1
P["avanzato/c1-indefiniti-doppio-plurale"] = ("C1", pagina("🧮", "Qualunque, ciascuno e il doppio plurale", "C1", [
  {"part": "Gli indefiniti", "teoria":
     tab(("<b>qualunque, qualsiasi</b>", "invariabili, sempre + nome singolare", "Chiamami a qualunque ora. Qualsiasi cosa succeda, avvisami."),
         ("<b>qualunque / qualsiasi</b> dopo il nome", "= ordinario, banale", "Non è un giorno qualunque: mi sposo!"),
         ("<b>ciascuno / ciascuna</b>", "= ogni singolo; il verbo al singolare", "Ciascuno porta qualcosa. Hanno ricevuto 50 euro ciascuno."),
         ("<b>chiunque</b>", "= qualunque persona (+ congiuntivo nella subordinata)", "Chiunque abbia bisogno può chiedere."),
         ("<b>alcuno</b> (dopo «non»)", "= nessuno", "Non c'è alcun problema. Senza alcuna difficoltà.")) +
     es("Attenzione: «qualunque» non ha plurale: qualunque documento / qualunque documenti ✗")},
  scegli([("1. Puoi venire ___ giorno della settimana.", ["qualunque", "qualunqui", "qualche"], "qualunque"),
          ("2. ___ partecipante riceverà un attestato.", ["Ciascuno", "Ciascun", "Ciascuni"], "Ciascun"),
          ("3. ___ voglia partecipare deve iscriversi entro venerdì.", ["Chiunque", "Qualunque", "Ciascuno"], "Chiunque"),
          ("4. Non ho ___ intenzione di rinunciare.", ["alcuna", "nessuno", "qualsiasi"], "alcuna"),
          ("5. Non è un lavoro ___: richiede grande precisione.", ["qualsiasi", "ciascuno", "alcuno"], "qualsiasi")],
         "1 · Scegli l'indefinito", "1 · Indefiniti", "e1"),
  {"part": "Il doppio plurale", "teoria":
     "alcuni nomi maschili in -o hanno <b>due plurali</b> con significati diversi: in <b>-a</b> (femminile, senso proprio o collettivo) e in <b>-i</b> (maschile, senso figurato)." +
     tab(("il muro", "le <b>mura</b> (della città)", "i <b>muri</b> (della casa)"),
         ("il braccio", "le <b>braccia</b> (del corpo)", "i <b>bracci</b> (del fiume, della gru)"),
         ("il ciglio", "le <b>ciglia</b> (degli occhi)", "i <b>cigli</b> (della strada)"),
         ("l'osso", "le <b>ossa</b> (del corpo)", "gli <b>ossi</b> (per il cane)"),
         ("il fondamento", "le <b>fondamenta</b> (dell'edificio)", "i <b>fondamenti</b> (di una teoria)"),
         ("il lenzuolo", "le <b>lenzuola</b> (il paio del letto)", "i <b>lenzuoli</b> (singoli)"),
         head=("singolare", "plurale in -a", "plurale in -i"))},
  menu(["mura", "muri", "ossa", "ossi", "cigli", "ciglia", "fondamenta", "fondamenti"],
       [("1. Le ___ medievali circondano il centro storico.", "mura"), ("2. Abbiamo dipinto i ___ della cucina.", "muri"),
        ("3. Cadendo si è rotto due ___.", "ossa"), ("4. Ha lunghe ___ nere.", "ciglia"),
        ("5. Erba alta sui ___ della strada.", "cigli"), ("6. Le ___ del palazzo sono state rinforzate.", "fondamenta"),
        ("7. Studiamo i ___ del diritto costituzionale.", "fondamenti"), ("8. Il cane rosicchia gli ___.", "ossi")],
       "2 · Quale plurale?", "2 · Doppio plurale", "e2"),
  libero("e3", 3, "Frasi tue", "Scrivi 4 frasi: una con «qualunque», una con «ciascuno», una con «le mura» o «i muri», una con «le braccia» o «i bracci».", ["Le frasi"], rows=5),
]))

PAGINE = [("%s.html" % k, d) for k, (lv, d) in P.items()]
ELENCO = [(k, lv, d) for k, (lv, d) in P.items()]
