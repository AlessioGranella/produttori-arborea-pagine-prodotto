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
.pif-copertina img{ display:block; width:100%; height:auto; border-radius:var(--pa-radius); }
.pif-sottotitolo{
  font-family:"Fredoka",sans-serif; font-weight:500; font-size:clamp(1.15rem,1.8vw,1.4rem);
  line-height:1.3; color:var(--pa-oro-scuro); margin:-6px 0 22px;
}
.pif-intro{ display:grid; grid-template-columns:minmax(0,.8fr) minmax(0,1.2fr); gap:clamp(24px,5vw,64px); align-items:start; }
@media (max-width:860px){ .pif-intro{ grid-template-columns:1fr; } }
.pif-intro h1{ font-size:clamp(2rem,3.6vw,2.9rem); line-height:1.1; }
.pif-titoletto{ margin-bottom:28px; }
.pif-schede{ display:grid; gap:clamp(18px,2.4vw,28px); grid-template-columns:repeat(auto-fit,minmax(320px,1fr)); }
.pif-schede .pa-scheda{ text-align:left; padding:32px 32px 30px; gap:14px; }
.pif-schede .pa-scheda h3{ font-size:1.3rem; }
.pif-schede .pa-scheda p{ font-size:1rem; }
.pif-etichetta{
  font-family:"Fredoka",sans-serif; font-weight:500; font-size:.8rem; letter-spacing:.08em;
  text-transform:uppercase; color:var(--pa-oro-scuro);
}
.pif-elenco{ list-style:none; margin:0; padding:0; display:grid; gap:10px; }
.pif-elenco li{ display:flex; gap:12px; align-items:flex-start; }
.pif-elenco svg{ width:18px; height:18px; flex:0 0 auto; margin-top:4px; fill:var(--pa-foglia); }
.pif-numeri{ margin-top:30px; text-align:left; grid-template-columns:repeat(2,minmax(0,1fr)); }
.pif-numeri .pa-numeri__voce{ border-top:3px solid var(--pa-oro); padding-top:16px; }
.pif-accordi{ text-align:center; }
.pif-accordi .pa-numeri__voce strong{ color:var(--pa-oro); font-size:clamp(3.4rem,7vw,5rem); }
.pif-accordi .pa-numeri__voce span{ color:var(--pa-sabbia); font-family:"Fredoka",sans-serif; font-size:1.1rem; }
.pif-accordi p{ max-width:60ch; margin:22px auto 0; color:var(--pa-sabbia); }
.pif-passi .pa-passo__numero{ background:var(--pa-campagna); }
.pif-passi .pa-passo p{ font-size:1rem; color:var(--pa-ferro); }
.pa-due__figura .pif-ill{ width:100%; height:auto; border-radius:0; box-shadow:none; aspect-ratio:auto; object-fit:contain; }
</style>
"""
testa = testa.replace("</head>", STILE + "</head>")

SPUNTA = ('<svg viewBox="0 0 512 512" aria-hidden="true"><path d="M173.9 439.4l-166.4-166.4c-10-10-10-26.2 0-36.2'
          'l36.2-36.2c10-10 26.2-10 36.2 0L192 312.7 432.1 72.6c10-10 26.2-10 36.2 0l36.2 36.2c10 10 10 26.2 0 36.2'
          'l-294.4 294.4c-10 10-26.2 10-36.2 0z"/></svg>')


def elenco(voci):
    return '<ul class="pif-elenco">' + "".join(f"<li>{SPUNTA}<span>{v}</span></li>" for v in voci) + "</ul>"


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

passi = "".join(
    f'<li class="pa-passo"><span class="pa-passo__numero">{i}</span><p>{t}</p></li>'
    for i, t in enumerate(OBIETTIVI, 1))

MAIN = f"""<main id="contenuto">

<!-- ====== 1. COPERTINA · widget Immagine nel contenitore (come sulle altre pagine progetto) ====== -->
<section class="pif-copertina">
  <div class="container">
    <img src="assets/img/pif-bovino-copertina.jpg" width="2000" height="737"
         alt="Bovini al pascolo in Sardegna. In alto i loghi FEASR, Repubblica Italiana, Regione Autonoma della Sardegna e PSR Sardegna 2014-2020">
  </div>
</section>

<!-- ====== 2. IL PROGETTO · contenitore 2 colonne: titoli | testo ====== -->
<section class="pa-hero">
  <div class="container">
    <p class="pa-hero__briciole">
      <a href="https://www.produttoriarborea.it/">Home</a> &nbsp;/&nbsp; Progetti &nbsp;/&nbsp; Bovino da carne nato e allevato in Sardegna
    </p>
    <div class="pif-intro">
      <div>
        <h1>Bovino da carne nato e allevato in Sardegna</h1>
        <p class="pif-sottotitolo">Progetto Integrato di Filiera</p>
      </div>
      <div>
        <h2>Il progetto</h2>
        <p class="testo-largo">La Cooperativa Produttori Arborea &egrave; capofila del Progetto Integrato di Filiera &laquo;Bovino da carne nato e allevato in Sardegna&raquo;. Il progetto &egrave; realizzato con il sostegno del Fondo europeo agricolo per lo sviluppo rurale (FEASR). Allevatori, cooperativa e strutture di trasformazione e vendita lavorano insieme per costruire una filiera integrata della carne bovina sarda, con particolare attenzione alla linea biologica. La filiera segue il vitello dalla nascita in allevamento all&rsquo;ingrasso, poi alla macellazione e infine alla vendita. Il progetto comprende anche attivit&agrave; di informazione e promozione della carne biologica sarda (sottomisura 3.2).</p>
      </div>
    </div>
  </div>
</section>

<!-- ====== 3. OBIETTIVI · 4 widget Icon box (numero + testo) ====== -->
<section class="fascia fascia--bianca">
  <div class="container">
    <h2 class="pif-titoletto">Obiettivi</h2>
    <ol class="pa-passi pif-passi">{passi}</ol>
  </div>
</section>

<!-- ====== 4. SOTTOMISURE 4.1 E 4.2 · contenitore 2 colonne, ciascuna con sfondo bianco ====== -->
<section class="fascia">
  <div class="container">
    <div class="pif-schede">
      <article class="pa-scheda">
        <span class="pif-etichetta">Sottomisura 4.1</span>
        <h3>Investimenti nelle aziende agricole</h3>
        <p>Le aziende aderenti hanno completato i propri interventi di miglioramento aziendale:</p>
        {elenco(INVESTIMENTI)}
        <p>Questi investimenti aumentano la capacit&agrave; produttiva, l&rsquo;efficienza e l&rsquo;autosufficienza alimentare degli allevamenti.</p>
      </article>
      <article class="pa-scheda">
        <span class="pif-etichetta">Sottomisura 4.2</span>
        <h3>Trasformazione e commercializzazione</h3>
        <p>Sono state completate le opere e le dotazioni per adeguare la macellazione, la lavorazione, la conservazione e la commercializzazione della carne bovina. Rientrano qui anche i sistemi che tengono separate e tracciabili le produzioni biologiche.</p>
      </article>
    </div>
  </div>
</section>

<!-- ====== 5. LA NUOVA STALLA · 2 colonne: titolo + testo + 2 Contatori | illustrazione ====== -->
<section class="fascia fascia--bianca">
  <div class="container pa-due">
    <div>
      <h2>La nuova stalla per l&rsquo;ingrasso biologico</h2>
      <p class="testo-largo">&Egrave; stata ultimata una nuova stalla dedicata alla linea biologica. Pu&ograve; ospitare 150 vitelli per ciclo, fino a 450 capi all&rsquo;anno a pieno regime. Il comparto biologico &egrave; gestito da ARBOBIO Societ&agrave; Agricola s.s., interamente controllata dalla Cooperativa Produttori Arborea. ARBOBIO tiene l&rsquo;allevamento biologico distinto da quello convenzionale e applica le procedure di certificazione e rintracciabilit&agrave;.</p>
      <div class="pa-numeri pif-numeri">
        <div class="pa-numeri__voce"><strong>150</strong><span>vitelli per ciclo</span></div>
        <div class="pa-numeri__voce"><strong>450</strong><span>capi all&rsquo;anno a pieno regime</span></div>
      </div>
    </div>
    <figure class="pa-due__figura" style="margin:0">
      <img class="pif-ill" src="assets/ill/pif-stalle-moderne-campagna.png" width="1799" height="804" alt="" loading="lazy">
    </figure>
  </div>
</section>

<!-- ====== 6. ACCORDI DI FILIERA · fondo campagna: Contatore + titolo + testo ====== -->
<section class="fascia fascia--scura pif-accordi">
  <div class="container">
    <h2>Accordi di filiera</h2>
    <div class="pa-numeri__voce" style="margin-top:22px"><strong>7</strong><span>anni di contratti di fornitura</span></div>
    <p>La Cooperativa e gli allevatori partecipanti hanno firmato contratti di fornitura della durata di sette anni, che garantiscono continuit&agrave; e stabilit&agrave; ai rapporti di filiera.</p>
  </div>
</section>

<!-- ====== 7. RISULTATI ATTESI · 2 colonne: illustrazione | titolo + testo + Icon list ====== -->
<section class="fascia">
  <div class="container pa-due pa-due--inverso">
    <div>
      <h2>Risultati attesi</h2>
      <p>A pieno regime, il progetto punta a:</p>
      {elenco(RISULTATI)}
    </div>
    <figure class="pa-due__figura" style="margin:0">
      <img class="pif-ill" src="assets/ill/pif-mucche-campagna.png" width="1800" height="984" alt="" loading="lazy">
    </figure>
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
