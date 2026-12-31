"""Mockup della pagina «1955–2025. Un percorso di crescita» (70 anni della Cooperativa).

Uscita: 70-anni.html (cartella sito/)
Header e footer: gli stessi della pagina PIF bovino (template già in linea sul sito).
Testi: alla lettera dal copy del cliente (22/12/2026).
Video: canale YouTube @produttoriarborea.
  - video celebrativo  «Produttori Arborea - 70 anni di Cooperazione»  YdkVcJPN2us
  - video 1-4          «70 anni di storia, persone e futuro», in ordine di
                       pubblicazione (13/11/2025, 16:14 → 16:17)

Uso:  python3 src/build-70-anni.py   (dalla cartella sito/)
"""
import re
from pathlib import Path

SITO = Path(__file__).resolve().parent.parent
pif = (SITO / "pif-bovino-sardegna.html").read_text(encoding="utf-8")
testa = pif[: pif.index("<main")]
coda = pif[pif.index("</main>") + len("</main>"):]

testa = re.sub(r"<title>.*?</title>",
               "<title>1955&ndash;2025. Un percorso di crescita &mdash; Produttori Arborea</title>", testa)
testa = re.sub(r'<meta name="description" content="[^"]*">',
               '<meta name="description" content="Settant\'anni di Produttori Arborea: il video celebrativo '
               'e le testimonianze di soci e dipendenti.">', testa)
# lo stile della pagina PIF non serve: al suo posto quello di questa pagina
testa = re.sub(r"\n<style>.*?</style>\n", "\n", testa, flags=re.S)

STILE = """
<style>
/* Solo per questa pagina. In Elementor ogni regola è un'impostazione del widget. */
.anni-intro h1{ font-size:clamp(2rem,3.6vw,2.9rem); line-height:1.1; margin-bottom:24px; }
.anni-intro p + p{ margin-top:16px; }
/* illustrazione al tratto in una sola tinta (campagna), PNG già tinto: in Elementor è un widget Immagine */
.anni-intro .pa-due__figura{ margin:0; }
.anni-intro .pa-due__figura img{ width:100%; height:auto; border-radius:0; box-shadow:none; aspect-ratio:auto; object-fit:contain; }
.anni-sezione h2{ margin-bottom:16px; }
.anni-sezione .testo-largo + .testo-largo{ margin-top:16px; }
.anni-video{ position:relative; aspect-ratio:16/9; background:var(--pa-notte); }
.anni-video iframe{ position:absolute; inset:0; width:100%; height:100%; border:0; }
.anni-video--grande{ margin-top:clamp(28px,4vw,44px); }
.anni-griglia{ display:grid; grid-template-columns:repeat(2,minmax(0,1fr)); gap:clamp(18px,2.4vw,28px);
  margin-top:clamp(28px,4vw,44px); }
@media (max-width:767px){ .anni-griglia{ grid-template-columns:1fr; } }
</style>
"""
testa = testa.replace("</head>", STILE + "</head>")


def video(vid, titolo, classe=""):
    return (f'<div class="anni-video{classe}"><iframe src="https://www.youtube-nocookie.com/embed/{vid}?rel=0" '
            f'title="{titolo}" loading="lazy" referrerpolicy="strict-origin-when-cross-origin" '
            'allow="accelerometer; autoplay; clipboard-write; encrypted-media; gyroscope; picture-in-picture; web-share" '
            'allowfullscreen></iframe></div>')


CELEBRATIVO = ("YdkVcJPN2us", "Produttori Arborea - 70 anni di Cooperazione")
TESTIMONIANZE = ["_xMD_U0J7mY", "MRU1xfri058", "OIBdIw10eUw", "5VrpC0VtmJc"]

griglia = "\n      ".join(
    video(v, f"70 anni di storia, persone e futuro ({i})") for i, v in enumerate(TESTIMONIANZE, 1))

MAIN = f"""<main id="contenuto">

<!-- ====== 1. INTRO · contenitore 2 colonne: Titolo (H1) + Editor di testo | Immagine (illustrazione campi) ====== -->
<section class="pa-hero anni-intro">
  <div class="container pa-due">
    <div>
      <h1>1955&ndash;2025. Un percorso di crescita</h1>
      <p>Dalla sua fondazione nel 1955, la Produttori Arborea ha attraversato settant&rsquo;anni di cambiamenti e sviluppo, accompagnando l&rsquo;evoluzione delle aziende agricole associate e del comparto agro-zootecnico in Sardegna.</p>
      <p>Un percorso caratterizzato dalla capacit&agrave; di rispondere alle trasformazioni del settore, consolidare la propria organizzazione e ampliare le attivit&agrave;, mantenendo al centro il rapporto con i soci e il sostegno alle imprese del territorio.</p>
      <p>Nel 2025, in occasione del settantesimo anniversario dalla fondazione, la Cooperativa ha celebrato questo importante traguardo ripercorrendo le principali tappe della propria storia e dando spazio alle esperienze di chi ha contribuito alla sua crescita.</p>
    </div>
    <figure class="pa-due__figura">
      <img src="assets/ill/70-campi-campagna.png" width="1400" height="784" alt="">
    </figure>
  </div>
</section>

<!-- ====== 2. SETTANT'ANNI DI STORIA · Titolo + Editor di testo + widget Video (YouTube) ====== -->
<section class="fascia fascia--bianca anni-sezione">
  <div class="container">
    <h2>Settant&rsquo;anni di storia</h2>
    <p class="testo-largo">Un video dedicato ai settant&rsquo;anni di Produttori Arborea ripercorre le origini della Cooperativa, le tappe pi&ugrave; significative del suo sviluppo e il percorso che l&rsquo;ha portata a essere la realt&agrave; di oggi.</p>
    {video(*CELEBRATIVO, classe=" anni-video--grande")}
  </div>
</section>

<!-- ====== 3. LE TESTIMONIANZE · Titolo + Editor di testo + 4 widget Video in griglia 2×2 (1 colonna su mobile) ====== -->
<section class="fascia anni-sezione">
  <div class="container">
    <h2>Le testimonianze</h2>
    <p class="testo-largo">La storia della Cooperativa &egrave; anche il risultato dell&rsquo;attivit&agrave; e dell&rsquo;esperienza delle persone che ne fanno parte.</p>
    <p class="testo-largo">In occasione del settantesimo anniversario, abbiamo raccolto le testimonianze di soci e dipendenti, per raccontare attraverso le loro voci il percorso di Produttori Arborea, il lavoro quotidiano e i cambiamenti che hanno accompagnato la sua evoluzione.</p>
    <div class="anni-griglia">
      {griglia}
    </div>
  </div>
</section>

</main>"""

out = SITO / "70-anni.html"
out.write_text(testa + MAIN + coda, encoding="utf-8")
print("ok:", out.name)


# ---------------------------------------------------------------------------
# Versione 2: hero con l'illustrazione grande, a tutta larghezza del contenitore,
# e sotto titolo + testi su una colonna. Il resto della pagina è identico.
# ---------------------------------------------------------------------------
STILE_V2 = """
<style>
/* v2: hero a una colonna, illustrazione grande sopra il titolo */
.anni-intro--grande .anni-copertina{ margin:0 0 clamp(32px,5vw,56px); }
.anni-intro--grande .anni-copertina img{ display:block; width:100%; height:auto; }
</style>
"""
inizio = MAIN.index("<!-- ====== 1. INTRO")
fine = MAIN.index("<!-- ====== 2. SETTANT")
paragrafi = MAIN[MAIN.index("<h1>", inizio):MAIN.index("    </div>\n    <figure", inizio)].rstrip()
HERO_V2 = f"""<!-- ====== 1. INTRO · Immagine grande (illustrazione campi) + Titolo (H1) + Editor di testo ====== -->
<section class="pa-hero anni-intro anni-intro--grande">
  <div class="container">
    <figure class="anni-copertina">
      <img src="assets/ill/70-campi-campagna-grande.png" width="1800" height="1008" alt="">
    </figure>
    <div class="testo-largo">
      {paragrafi}
    </div>
  </div>
</section>

"""
out2 = SITO / "70-anni_v2.html"
out2.write_text(testa.replace("</head>", STILE_V2 + "</head>") + MAIN[:inizio] + HERO_V2 + MAIN[fine:] + coda,
                encoding="utf-8")
print("ok:", out2.name)


# ---------------------------------------------------------------------------
# Versione 3: come la v2, ma in apertura la foto della pietra (Immagini/Pietra
# Produttori Arborea_edit.jpg) al posto dell'illustrazione. Ottimizzata per il web:
# WebP 1746 e 1000 px (q80) + JPEG progressivo di riserva, senza EXIF.
# In Elementor: widget Immagine con il JPEG o il WebP 1746 caricato in Media.
# ---------------------------------------------------------------------------
FOTO = ('<picture>\n'
        '        <source type="image/webp" srcset="assets/img/70-pietra-1000.webp 1000w, assets/img/70-pietra-1746.webp 1746w" '
        'sizes="(max-width:1140px) 100vw, 1092px">\n'
        '        <img src="assets/img/70-pietra.jpg" width="1746" height="1536" '
        'alt="La pietra con il marchio Produttori Arborea e la scritta «dal 1955» all\'ingresso della Cooperativa">\n'
        '      </picture>')
HERO_V3 = re.sub(r'<img src="assets/ill/70-campi-campagna-grande.png"[^>]*>', FOTO, HERO_V2).replace(
    "Immagine grande (illustrazione campi)", "Immagine grande (foto della pietra)")
out3 = SITO / "70-anni_v3.html"
out3.write_text(testa.replace("</head>", STILE_V2 + "</head>") + MAIN[:inizio] + HERO_V3 + MAIN[fine:] + coda,
                encoding="utf-8")
print("ok:", out3.name)


# ---------------------------------------------------------------------------
# Versione 4: come la v3, con la foto rifilata (-240 px di cielo in alto,
# -300 px di erba in basso sull'originale 1746×1536 → 1746×996).
# ---------------------------------------------------------------------------
HERO_V4 = (HERO_V3.replace("70-pietra-1000.webp", "70-pietra-rifilata-1000.webp")
                  .replace("70-pietra-1746.webp", "70-pietra-rifilata-1746.webp")
                  .replace("70-pietra.jpg", "70-pietra-rifilata.jpg")
                  .replace('width="1746" height="1536"', 'width="1746" height="996"'))
out4 = SITO / "70-anni_v4.html"
out4.write_text(testa.replace("</head>", STILE_V2 + "</head>") + MAIN[:inizio] + HERO_V4 + MAIN[fine:] + coda,
                encoding="utf-8")
print("ok:", out4.name)


# ---------------------------------------------------------------------------
# Versione 5: come la v4, con titolo e testi sotto la foto centrati
# (blocco al centro del contenitore, testo allineato al centro).
# In Elementor: Allineamento «centro» su Titolo ed Editor di testo, larghezza massima del contenitore.
# ---------------------------------------------------------------------------
STILE_V5 = """
<style>
/* v5: testo della hero centrato */
.anni-intro--centrata .testo-largo{ margin-inline:auto; text-align:center; }
</style>
"""
HERO_V5 = HERO_V4.replace('class="pa-hero anni-intro anni-intro--grande"',
                          'class="pa-hero anni-intro anni-intro--grande anni-intro--centrata"')
out5 = SITO / "70-anni_v5.html"
out5.write_text(testa.replace("</head>", STILE_V2 + STILE_V5 + "</head>") + MAIN[:inizio] + HERO_V5 + MAIN[fine:] + coda,
                encoding="utf-8")
print("ok:", out5.name)


# ---------------------------------------------------------------------------
# Versione 6: come la v5 (testo centrato), con la foto «Totem Ritocco»
# (Immagini/Totem Ritocco.jpg, 4608×3072, non rifilata) al posto della pietra.
# Web: WebP 2000 e 1000 px (q80) + JPEG progressivo 2000 px, senza EXIF.
# ---------------------------------------------------------------------------
HERO_V6 = (HERO_V5.replace("70-pietra-rifilata-1000.webp 1000w", "70-totem-1000.webp 1000w")
                  .replace("70-pietra-rifilata-1746.webp 1746w", "70-totem-2000.webp 2000w")
                  .replace("70-pietra-rifilata.jpg", "70-totem.jpg")
                  .replace('width="1746" height="996"', 'width="2000" height="1333"'))
HERO_V6 = re.sub(r'alt="[^"]*"', 'alt="Il totem e la pietra con il marchio Produttori Arborea davanti allo stabilimento della Cooperativa"',
                 HERO_V6)
HERO_V6 = HERO_V6.replace("(foto della pietra)", "(foto Totem)")
out6 = SITO / "70-anni_v6.html"
out6.write_text(testa.replace("</head>", STILE_V2 + STILE_V5 + "</head>") + MAIN[:inizio] + HERO_V6 + MAIN[fine:] + coda,
                encoding="utf-8")
print("ok:", out6.name)


# ---------------------------------------------------------------------------
# Versione 7: come la v6, con il titolo su una riga: l'H1 esce dalla colonna
# stretta dei paragrafi e usa tutta la larghezza del contenitore (centrato).
# Su schermi stretti va a capo da solo. Anche la colonna dei paragrafi è più larga (52rem).
# ---------------------------------------------------------------------------
STILE_V7 = """
<style>
/* v7: titolo della hero su una riga, a tutta larghezza */
.anni-intro--centrata h1{ text-align:center; }
@media (min-width:1024px){ .anni-intro--centrata h1{ white-space:nowrap; } }
/* colonna dei paragrafi allargata: circa la larghezza del titolo */
.anni-intro--centrata .testo-largo{ max-width:52rem; }
/* idem nelle sezioni dei video: titolo e testo centrati, colonna larga; i video restano a tutta larghezza */
.anni-sezione h2{ text-align:center; }
@media (min-width:1024px){ .anni-sezione h2{ white-space:nowrap; } }
.anni-sezione .testo-largo{ max-width:52rem; margin-inline:auto; text-align:center; }
</style>
"""
h1 = re.search(r"\s*<h1>.*?</h1>", HERO_V6).group(0)
HERO_V7 = HERO_V6.replace(h1, "").replace('    <div class="testo-largo">', "    " + h1.strip() + '\n    <div class="testo-largo">', 1)
out7 = SITO / "70-anni_v7.html"
out7.write_text(testa.replace("</head>", STILE_V2 + STILE_V5 + STILE_V7 + "</head>") + MAIN[:inizio] + HERO_V7 + MAIN[fine:] + coda,
                encoding="utf-8")
print("ok:", out7.name)


# ---------------------------------------------------------------------------
# Versione 8: come la v7, con tutti i paragrafi giustificati e l'ultima riga
# al centro («giustificato centrale»), sillabazione italiana per evitare buchi.
# In Elementor: Editor di testo → Allineamento «giustificato» + CSS personalizzato
# selector p { text-align-last:center; hyphens:auto; }
# ---------------------------------------------------------------------------
STILE_V8 = """
<style>
/* v8: giustificato con ultima riga centrata */
.anni-intro--centrata .testo-largo p,
.anni-sezione .testo-largo{ text-align:justify; text-align-last:center; hyphens:auto; -webkit-hyphens:auto; }
</style>
"""
out8 = SITO / "70-anni_v8.html"
out8.write_text(testa.replace("</head>", STILE_V2 + STILE_V5 + STILE_V7 + STILE_V8 + "</head>") + MAIN[:inizio] + HERO_V7 + MAIN[fine:] + coda,
                encoding="utf-8")
print("ok:", out8.name)


# ---------------------------------------------------------------------------
# Versione 9: come la v8, con la foto Totem rifilata in basso: via prato e siepe,
# il taglio arriva al cordolo sotto la pietra (4608×3072 → 4608×2327, circa 2:1).
# Colonna dei testi più larga: da 52rem a 60rem (circa 960 px), hero e sezioni video.
# ---------------------------------------------------------------------------
STILE_V9 = """
<style>
/* v9: colonna dei testi più larga */
.anni-intro--centrata .testo-largo,
.anni-sezione .testo-largo{ max-width:60rem; }
</style>
"""
HERO_V9 = (HERO_V7.replace("70-totem-1000.webp", "70-totem-rifilata-1000.webp")
                  .replace("70-totem-2000.webp", "70-totem-rifilata-2000.webp")
                  .replace("70-totem.jpg", "70-totem-rifilata.jpg")
                  .replace('width="2000" height="1333"', 'width="2000" height="1010"'))
out9 = SITO / "70-anni_v9.html"
out9.write_text(testa.replace("</head>", STILE_V2 + STILE_V5 + STILE_V7 + STILE_V8 + STILE_V9 + "</head>") + MAIN[:inizio] + HERO_V9 + MAIN[fine:] + coda,
                encoding="utf-8")
print("ok:", out9.name)


# ---------------------------------------------------------------------------
# Versione 10: come la v9, con i testi rivisti dal cliente (29/12/2026), alla lettera.
# Hero: tre paragrafi nuovi. Sezione video: «La storia della Cooperativa».
# Testimonianze: «La Cooperativa attraverso le persone»; sotto ogni video la didascalia
# con i nomi (testo secondario ferro, come le righe <small> del kit) e il paragrafo che la segue.
# In Elementor: per ogni video un widget Video + un Editor di testo (didascalia + paragrafo).
# ---------------------------------------------------------------------------
STILE_V10 = """
<style>
/* v10: didascalie sotto i video delle testimonianze */
.anni-griglia{ align-items:start; }
.anni-voce{ margin:0; }
.anni-voce figcaption{ margin-top:16px; }
.anni-voce .anni-nomi{ color:var(--pa-ferro); font-size:.86rem; line-height:1.45; margin:0 0 10px; }
.anni-voce p{ margin:0; }
</style>
"""
INTRO_V10 = """      <p>Fondata nel 1955 per offrire supporto alle aziende agricole del territorio, la Produttori Arborea ha accompagnato nel tempo l&rsquo;evoluzione dell&rsquo;agricoltura e dell&rsquo;allevamento in Sardegna.</p>
      <p>Nel corso di settant&rsquo;anni di attivit&agrave;, ha ampliato i propri ambiti di intervento, sviluppato nuovi servizi e rafforzato il proprio ruolo nel comparto agro-zootecnico, mantenendo al centro il rapporto con i soci e la valorizzazione delle produzioni.</p>
      <p>Il 2025 ha rappresentato un&rsquo;occasione per ripercorrere le tappe pi&ugrave; significative di questa storia e riconoscere il contributo delle persone che hanno partecipato alla crescita della Cooperativa.</p>"""
vecchi = re.search(r"      <p>Dalla sua fondazione.*?</p>\n      <p>.*?</p>\n      <p>.*?</p>", HERO_V9, flags=re.S).group(0)
HERO_V10 = HERO_V9.replace(vecchi, INTRO_V10)

VOCI = [
    ("Giuseppe e Brigitte Lasi (Azienda Agricola F.lli Lasi), Damiano De Vecchi (Responsabile Produzione stabilimento Primoverde) e Federica Petucco (Azienda Agricola Petucco Sandro e Marco).",
     "Attraverso i loro ricordi e le esperienze personali, raccontano il rapporto con la Cooperativa, il significato che ha avuto e continua ad avere nel loro percorso."),
    ("Renato Beltrame (Azienda Agricola Beltrame Antonio e Renato), Sandra Panetto (Responsabile Crediti), Francesca Pilloni (Responsabile fiscale e Ufficio Soci), Alice Zambon (Referente ID animale), Giorgio e Flora Torresan (Azienda Agricola Torresan Mauro e Giorgio) e Antonello Fettamelli (Referente ricevimento e picking stabilimento Primoverde).",
     "I loro racconti ripercorrono i ricordi legati alla Cooperativa e restituiscono il valore di un&rsquo;esperienza condivisa, vissuta attraverso ruoli e percorsi diversi."),
    ("Renzo Capraro (Azienda Agricola F.lli Capraro), Daniele Arfeli (Referente PLC e impianto Pellet), Daniele De Vecchi (Referente impianto di stoccaggio primari), Gianni Beltrame (Referente A.V.B.), Vittorio Signor (Azienda Agricola Signor Vittorio e Manuele) e Federica Delussu (impiegata amministrativa Punto Vendita Meridoro Sologo).",
     "Attraverso ricordi e testimonianze personali, raccontano cosa significa far parte della Cooperativa e come il rapporto con essa si &egrave; sviluppato nel corso degli anni."),
    ("Gianni Sardo (Azienda Agricola Sardo Lorenzo e Giovanni), Paola Uras (Impiegata Amministrativa), Paolo Carta (Operatore Centro lavorazioni carni Rossopregio, oggi Responsabile Commerciale Rossopregio), Davide Garau (Operatore Centro Allevamento Rossopregio, oggi Responsabile Approvvigionamenti Rossopregio), Andrea Poli e Maria ed Elia Poli (Azienda Agricola Poli Andrea).",
     "Le loro testimonianze raccontano i ricordi legati alla Cooperativa, il valore dell&rsquo;appartenenza e il significato di averne condiviso il percorso."),
]
voci = "\n      ".join(
    f'<figure class="anni-voce">\n        {video(v, f"70 anni di storia, persone e futuro ({i})")}\n'
    f'        <figcaption>\n          <p class="anni-nomi">{nomi}</p>\n          <p>{testo}</p>\n        </figcaption>\n      </figure>'
    for i, (v, (nomi, testo)) in enumerate(zip(TESTIMONIANZE, VOCI), 1))

SEZIONI_V10 = f"""<!-- ====== 2. LA STORIA DELLA COOPERATIVA · Titolo + Editor di testo + widget Video (YouTube) ====== -->
<section class="fascia fascia--bianca anni-sezione">
  <div class="container">
    <h2>La storia della Cooperativa</h2>
    <p class="testo-largo">Un video dedicato ai settant&rsquo;anni di Produttori Arborea ripercorre le principali tappe della storia della Cooperativa e i cambiamenti che ne hanno accompagnato lo sviluppo nel corso degli anni.</p>
    {video(*CELEBRATIVO, classe=" anni-video--grande")}
  </div>
</section>

<!-- ====== 3. LA COOPERATIVA ATTRAVERSO LE PERSONE · Titolo + Editor di testo + 4 × (Video + didascalia) in griglia 2×2 (1 colonna su mobile) ====== -->
<section class="fascia anni-sezione">
  <div class="container">
    <h2>La Cooperativa attraverso le persone</h2>
    <p class="testo-largo">La storia della Cooperativa &egrave; legata anche alle esperienze di chi, nel corso degli anni, ha contribuito alla sua attivit&agrave; e al suo sviluppo.</p>
    <p class="testo-largo">Attraverso le testimonianze di soci e dipendenti, emergono esperienze e punti di vista sul lavoro quotidiano, sull&rsquo;evoluzione della Cooperativa e sui cambiamenti che ne hanno accompagnato la storia.</p>
    <div class="anni-griglia">
      {voci}
    </div>
  </div>
</section>

</main>"""
out10 = SITO / "70-anni_v10.html"
out10.write_text(testa.replace("</head>", STILE_V2 + STILE_V5 + STILE_V7 + STILE_V8 + STILE_V9 + STILE_V10 + "</head>")
                 + MAIN[:inizio] + HERO_V10 + SEZIONI_V10 + coda, encoding="utf-8")
print("ok:", out10.name)


# ---------------------------------------------------------------------------
# Versione 11: come la v10, con il ruolo di Davide Garau corretto dal cliente (31/12/2026).
# ---------------------------------------------------------------------------
GARAU_V10 = "Davide Garau (Operatore Centro Allevamento Rossopregio, oggi Responsabile Approvvigionamenti Rossopregio)"
GARAU_V11 = "Davide Garau (Responsabile approvvigionamento bestiame Centro Allevamento Rossopregio)"
pagina10 = out10.read_text(encoding="utf-8")
assert pagina10.count(GARAU_V10) == 1
out11 = SITO / "70-anni_v11.html"
out11.write_text(pagina10.replace(GARAU_V10, GARAU_V11), encoding="utf-8")
print("ok:", out11.name)


# ---------------------------------------------------------------------------
# Versione 12: come la v11, ma Davide Garau mantiene il ruolo di prima
# («Operatore Centro Allevamento Rossopregio, oggi …») con il ruolo nuovo dopo «oggi»
# (vocale del cliente, 31/12/2026).
# ---------------------------------------------------------------------------
GARAU_V12 = ("Davide Garau (Operatore Centro Allevamento Rossopregio, oggi "
             "Responsabile approvvigionamento bestiame Centro Allevamento Rossopregio)")
pagina11 = out11.read_text(encoding="utf-8")
assert pagina11.count(GARAU_V11) == 1
out12 = SITO / "70-anni_v12.html"
out12.write_text(pagina11.replace(GARAU_V11, GARAU_V12), encoding="utf-8")
print("ok:", out12.name)
