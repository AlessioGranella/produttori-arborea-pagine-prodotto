"""Mockup della pagina progetto «Bovino da carne nato e allevato in Sardegna».

Uscita: pif-bovino-sardegna.html (cartella sito/)
Header: copiato dal mockup Rossopregio (è il template header già in linea).
Footer: quello delle pagine /progetti/ del sito live (solo contatti della sede).
Testi: alla lettera dalla struttura del cliente (18/12/2026).
Immagine header: Copertina-progetto-Promobovis.jpg del sito live, senza il logo
Promobovis (originale in src/pif-bovino-copertina-originale.jpg).

Uso:  python3 src/build-pif-bovino.py   (dalla cartella sito/)
"""
import re
from pathlib import Path

SITO = Path(__file__).resolve().parent.parent
rp = (SITO / "rossopregio-punti-vendita.html").read_text(encoding="utf-8")
testa = rp[: rp.index("<main")]
coda_footer = rp[rp.index('<div class="pa-footer__legale">'):]

testa = testa.replace('<html lang="it" class="theme-carni">', '<html lang="it">')
testa = re.sub(r"<title>.*?</title>",
               "<title>Bovino da carne nato e allevato in Sardegna &mdash; Produttori Arborea</title>", testa)
testa = re.sub(r'<meta name="description" content="[^"]*">',
               '<meta name="description" content="Progetto Integrato di Filiera «Bovino da carne nato e allevato in '
               'Sardegna»: la filiera integrata della carne bovina sarda, con particolare attenzione alla linea biologica.">',
               testa)
testa = testa.replace(' aria-current="page"', "")

STILE = """
<style>
/* Solo per questa pagina. In Elementor ogni regola è un'impostazione del widget. */
.pif-copertina{ padding-top:clamp(24px,3vw,40px); }
.pif-copertina img{ display:block; width:100%; height:auto; }
.pif-testo > *{ max-width:820px; }
.pif-testo h1{ font-size:clamp(2rem,3.6vw,2.8rem); line-height:1.1; margin-bottom:8px; }
.pif-testo h2{ font-size:clamp(1.35rem,2vw,1.6rem); margin:40px 0 12px; }
.pif-testo ul{ margin:0 0 1em; padding-left:1.2em; }
.pif-testo li{ margin:4px 0; }
.pif-testo li::marker{ color:var(--pa-campagna); }
</style>
"""
testa = testa.replace("</head>", STILE + "</head>")

def elenco(voci):
    return "<ul>" + "".join(f"<li>{v}</li>" for v in voci) + "</ul>"


OBIETTIVI = [
    "Valorizzare il bovino nato e allevato in Sardegna e rendere stabili i rapporti tra allevatori e Cooperativa",
    "Sviluppare una linea di carne bovina biologica certificata e tracciabile",
    "Migliorare l&rsquo;efficienza delle aziende e la loro autosufficienza nei foraggi",
    "Aumentare le vendite di carne nel punto vendita della cooperativa",
]
INVESTIMENTI = ["macchine e attrezzature", "strutture zootecniche e depositi", "recinzioni",
                "miglioramento dei pascoli", "produzione e conservazione dei foraggi", "gestione delle risorse idriche"]
RISULTATI = ["aumentare la quota di carne biologica sul totale prodotto dalla filiera",
             "far crescere le vendite nel punto vendita della cooperativa",
             "dare alle aziende pi&ugrave; foraggi prodotti in proprio, una gestione degli allevamenti pi&ugrave; "
             "efficiente e conferimenti programmati"]


MAIN = f"""<main id="contenuto">

<!-- ====== 1. COPERTINA · widget Immagine ====== -->
<section class="pif-copertina">
  <div class="container">
    <img src="assets/img/pif-bovino-copertina.jpg" width="2000" height="737"
         alt="Bovini al pascolo in Sardegna. In alto i loghi FEASR, Repubblica Italiana, Regione Autonoma della Sardegna e PSR Sardegna 2014-2020">
  </div>
</section>

<!-- ====== 2. TESTO · una colonna: widget Titolo + Editor di testo ====== -->
<section class="fascia">
  <div class="container pif-testo">
    <h1>Bovino da carne nato e allevato in Sardegna</h1>

    <h2>Il progetto</h2>
    <p>La Cooperativa Produttori Arborea &egrave; capofila del Progetto Integrato di Filiera &laquo;Bovino da carne nato e allevato in Sardegna&raquo;. Il progetto &egrave; realizzato con il sostegno del Fondo europeo agricolo per lo sviluppo rurale (FEASR). Allevatori, cooperativa e strutture di trasformazione e vendita lavorano insieme per costruire una filiera integrata della carne bovina sarda, con particolare attenzione alla linea biologica. La filiera segue il vitello dalla nascita in allevamento all&rsquo;ingrasso, poi alla macellazione e infine alla vendita. Il progetto comprende anche attivit&agrave; di informazione e promozione della carne biologica sarda (sottomisura 3.2).</p>

    <h2>Obiettivi</h2>
    {elenco(OBIETTIVI)}

    <h2>Sottomisura 4.1 &ndash; Investimenti nelle aziende agricole</h2>
    <p>Le aziende aderenti hanno completato i propri interventi di miglioramento aziendale:</p>
    {elenco(INVESTIMENTI)}
    <p>Questi investimenti aumentano la capacit&agrave; produttiva, l&rsquo;efficienza e l&rsquo;autosufficienza alimentare degli allevamenti.</p>

    <h2>Sottomisura 4.2 &ndash; Trasformazione e commercializzazione</h2>
    <p>Sono state completate le opere e le dotazioni per adeguare la macellazione, la lavorazione, la conservazione e la commercializzazione della carne bovina. Rientrano qui anche i sistemi che tengono separate e tracciabili le produzioni biologiche.</p>

    <h2>La nuova stalla per l&rsquo;ingrasso biologico</h2>
    <p>&Egrave; stata ultimata una nuova stalla dedicata alla linea biologica. Pu&ograve; ospitare 150 vitelli per ciclo, fino a 450 capi all&rsquo;anno a pieno regime. Il comparto biologico &egrave; gestito da ARBOBIO Societ&agrave; Agricola s.s., interamente controllata dalla Cooperativa Produttori Arborea. ARBOBIO tiene l&rsquo;allevamento biologico distinto da quello convenzionale e applica le procedure di certificazione e rintracciabilit&agrave;.</p>

    <h2>Accordi di filiera</h2>
    <p>La Cooperativa e gli allevatori partecipanti hanno firmato contratti di fornitura della durata di sette anni, che garantiscono continuit&agrave; e stabilit&agrave; ai rapporti di filiera.</p>

    <h2>Risultati attesi</h2>
    <p>A pieno regime, il progetto punta a:</p>
    {elenco(RISULTATI)}
  </div>
</section>

</main>

<!-- ==================================================================
     FOOTER — sul sito è già il template footer delle pagine progetto.
     ================================================================== -->
<footer class="pa-footer">
  <div class="pa-footer__social">
    <div class="container">
      <div class="pa-footer__contatti">
        <img src="assets/loghi/produttori-arborea-cerchio.png" alt="Produttori Arborea">
        <div>
          <h4>Contatti</h4>
          <ul>
            <li><a href="tel:0039078380321">(+39) 0783 80321</a></li>
            <li><a href="mailto:info@produttoriarborea.it">info@produttoriarborea.it</a></li>
            <li><span>Strada 14 Ovest - 09092 Arborea (OR)</span></li>
          </ul>
        </div>
      </div>
    </div>
  </div>

  """

# le icone dei contatti: le stesse del footer Rossopregio
icone = re.findall(r"<li>(<svg.*?</svg>)", rp[rp.index('<footer'):], flags=re.S)[:3]
for ic, pre in zip(icone, ('<li><a href="tel', '<li><a href="mailto', '<li><span>Strada 14')):
    MAIN = MAIN.replace(pre, pre[:4] + ic + pre[4:], 1)

out = SITO / "pif-bovino-sardegna.html"
out.write_text(testa + MAIN + coda_footer, encoding="utf-8")
print("ok:", out.name)
