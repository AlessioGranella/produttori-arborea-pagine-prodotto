"""Template Elementor (.json) della pagina progetto «Bovino da carne nato e allevato in Sardegna».

Uscita: elementor/pif-bovino-sardegna_v2.json
Replica del mockup pif-bovino-sardegna.html (build-pif-bovino.py): testi alla lettera,
copertina senza stondature, niente briciole, niente illustrazioni, box senza ombra.
Header e footer NON sono nel JSON: sul sito sono i template del tema.

Import: WordPress > Template > Libreria template > Importa template.
Poi nella pagina: icona cartella «Aggiungi template» > I miei template > Inserisci.

Colori collegati ai Colori globali del kit 1101:
  primary #004928 (campagna) · text #535A60 (ferro) · f929e7e #FFF7F1 (sabbia)

Uso:  python3 src/build-elementor-json-pif.py   (dalla cartella sito/)
"""
import json
import secrets
from pathlib import Path

SITO = Path(__file__).resolve().parent.parent
QUADRO = (SITO / "elementor/widget-quadro-economico-pif.html").read_text(encoding="utf-8").strip()
BASE = "https://alessiogranella.github.io/produttori-arborea-pagine-prodotto/assets/"

CAMPAGNA, FERRO, SABBIA, FOGLIA = "#004928", "#535A60", "#FFF7F1", "#95C11F"
G = lambda chiave, colore: {chiave: f"globals/colors?id={colore}"}


def uid():
    return secrets.token_hex(4)[:7]


def px(v, unit="px"):
    return {"unit": unit, "size": v, "sizes": []}


def box(t, r, b, l, unit="px"):
    return {"unit": unit, "top": str(t), "right": str(r), "bottom": str(b), "left": str(l), "isLinked": False}


def gap(v):
    return {"unit": "px", "size": v, "column": str(v), "row": str(v), "isLinked": True}


def tipo(famiglia, peso, size, size_m=None, lh=None, prefix="typography"):
    s = {f"{prefix}_typography": "custom", f"{prefix}_font_family": famiglia,
         f"{prefix}_font_weight": str(peso), f"{prefix}_font_size": px(size)}
    if size_m:
        s[f"{prefix}_font_size_tablet"] = px(round((size + size_m) / 2))
        s[f"{prefix}_font_size_mobile"] = px(size_m)
    if lh:
        s[f"{prefix}_line_height"] = {"unit": "em", "size": lh, "sizes": []}
    return s


def widget(tipo_w, settings):
    return {"id": uid(), "elType": "widget", "widgetType": tipo_w, "settings": settings, "elements": []}


def contenitore(figli, settings=None, inner=False):
    return {"id": uid(), "elType": "container", "isInner": inner, "settings": settings or {}, "elements": figli}


def sezione(figli, sfondo="sabbia", pad=(92, 92), pad_t=(64, 64), pad_m=(48, 48), gap_v=16, centrato=False):
    """Fascia a tutta larghezza con contenuto a 1140 px (come .fascia + .container del mockup)."""
    s = {
        "content_width": "boxed", "boxed_width": px(1140),
        "flex_direction": "column", "flex_direction_tablet": "column", "flex_direction_mobile": "column",
        "flex_align_items": "center" if centrato else "stretch",
        "flex_gap": gap(gap_v),
        "padding": box(pad[0], 24, pad[1], 24),
        "padding_tablet": box(pad_t[0], 32, pad_t[1], 32),
        "padding_mobile": box(pad_m[0], 16, pad_m[1], 16),
        "background_background": "classic",
    }
    if sfondo == "sabbia":
        s.update({"background_color": SABBIA, "__globals__": G("background_color", "f929e7e")})
    elif sfondo == "campagna":
        s.update({"background_color": CAMPAGNA, "__globals__": G("background_color", "primary")})
    else:
        s["background_color"] = "#FFFFFF"
    return contenitore(figli, s)


def colonna_testo(figli, larghezza=680, gap_v=16):
    """Colonna di lettura (.testo-largo, circa 64 battute): 680 px su desktop, piena su tablet e telefono."""
    return contenitore(figli, {
        "content_width": "full",
        "width": px(larghezza), "width_tablet": px(100, "%"), "width_mobile": px(100, "%"),
        "flex_direction": "column", "flex_gap": gap(gap_v), "padding": box(0, 0, 0, 0),
    }, inner=True)


def griglia(figli, colonne, colonne_t, colonne_m, righe, righe_t, righe_m, gap_v=28):
    return contenitore(figli, {
        "container_type": "grid", "content_width": "full",
        "grid_columns_grid": px(colonne, "fr"), "grid_columns_grid_tablet": px(colonne_t, "fr"),
        "grid_columns_grid_mobile": px(colonne_m, "fr"),
        "grid_rows_grid": px(righe, "fr"), "grid_rows_grid_tablet": px(righe_t, "fr"),
        "grid_rows_grid_mobile": px(righe_m, "fr"),
        "grid_gaps": {"unit": "px", "column": str(gap_v), "row": str(gap_v), "isLinked": True},
        "grid_auto_flow": "row", "padding": box(0, 0, 0, 0),
    }, inner=True)


def titolo(testo, tag="h2", size=43, size_m=29, bianco=False, centrato=False, margine=None):
    s = {"title": testo, "header_size": tag, **tipo("Fredoka", 600, size, size_m, 1.2)}
    if bianco:
        s["title_color"] = "#FFFFFF"
    else:
        s["title_color"] = CAMPAGNA
        s["__globals__"] = G("title_color", "primary")
    if centrato:
        s["align"] = "center"
    if margine:
        s["_margin"] = box(0, 0, margine, 0)
    return widget("heading", s)


def testo(html, size=17, size_m=16, colore=None, centrato=False, larghezza=None):
    s = {"editor": html, **tipo("Roboto Flex", 400, size, size_m, 1.6)}
    if colore:
        s["text_color"] = colore
    else:
        s["text_color"] = FERRO
        s["__globals__"] = G("text_color", "text")
    if centrato:
        s["align"] = "center"
    if larghezza:  # .pif-accordi p { max-width:60ch }
        s.update({"_element_width": "initial", "_element_custom_width": px(larghezza),
                  "_element_width_tablet": "initial", "_element_custom_width_tablet": px(100, "%"),
                  "_element_width_mobile": "initial", "_element_custom_width_mobile": px(100, "%")})
    return widget("text-editor", s)


def elenco(voci, size=17):
    """Icon list con la spunta foglia (.pif-elenco)."""
    return widget("icon-list", {
        "view": "traditional",
        "icon_list": [{"_id": uid(), "text": v,
                       "selected_icon": {"value": "fas fa-check", "library": "fa-solid"},
                       "link": {"url": ""}} for v in voci],
        "space_between": px(10),
        "icon_color": FOGLIA, "icon_size": px(16), "icon_self_align": "left",
        "icon_self_vertical_align": "flex-start", "icon_vertical_offset": px(5),
        "text_indent": px(12),
        "text_color": FERRO, "__globals__": G("text_color", "text"),
        **tipo("Roboto Flex", 400, size, 16, 1.6, prefix="icon_typography"),
    })


def p(*righe):
    return "".join(f"<p>{r}</p>" for r in righe)


# ---------------------------------------------------------------- 1. COPERTINA
copertina = sezione([
    widget("image", {
        "image": {"url": BASE + "img/pif-bovino-copertina.jpg", "id": "", "size": "",
                  "alt": "Bovini al pascolo in Sardegna. In alto i loghi FEASR, Repubblica Italiana, "
                         "Regione Autonoma della Sardegna e PSR Sardegna 2014-2020", "source": "library"},
        "image_size": "full", "width": px(100, "%"), "align": "center",
        "image_border_radius": box(0, 0, 0, 0) | {"isLinked": True},
    }),
], pad=(40, 0), pad_t=(32, 0), pad_m=(24, 0))

# ---------------------------------------------------------------- 2. IL PROGETTO
progetto = sezione([
    titolo("Il progetto"),
    colonna_testo([testo(p(
        "La Cooperativa Produttori Arborea è capofila del Progetto Integrato di Filiera «Bovino da carne nato e "
        "allevato in Sardegna». Il progetto è realizzato con il sostegno del Fondo europeo agricolo per lo "
        "sviluppo rurale (FEASR). Allevatori, cooperativa e strutture di trasformazione e vendita lavorano "
        "insieme per costruire una filiera integrata della carne bovina sarda, con particolare attenzione alla "
        "linea biologica. La filiera segue il vitello dalla nascita in allevamento all'ingrasso, poi alla "
        "macellazione e infine alla vendita. Il progetto comprende anche attività di informazione e promozione "
        "della carne biologica sarda (sottomisura 3.2)."))]),
], pad=(76, 88), pad_t=(56, 64), pad_m=(40, 48))

# ---------------------------------------------------------------- 3. OBIETTIVI
OBIETTIVI = [
    "Valorizzare il bovino nato e allevato in Sardegna e rendere stabili i rapporti tra allevatori e Cooperativa",
    "Sviluppare una linea di carne bovina biologica certificata e tracciabile",
    "Migliorare l'efficienza delle aziende e la loro autosufficienza nei foraggi",
    "Aumentare le vendite di carne nel punto vendita della cooperativa",
]


def passo(n, t):
    numero = contenitore([
        widget("heading", {"title": str(n), "header_size": "span", "align": "center",
                           "title_color": "#FFFFFF", **tipo("Fredoka", 600, 17, None, 1.0)}),
    ], {
        "content_width": "full", "width": px(44), "min_height": px(44),
        "flex_direction": "column", "flex_justify_content": "center", "flex_align_items": "center",
        "padding": box(0, 0, 0, 0), "_flex_shrink": 0,
        "background_background": "classic", "background_color": CAMPAGNA,
        "border_border": "solid", "border_width": box(3, 3, 3, 3) | {"isLinked": True}, "border_color": CAMPAGNA,
        "border_radius": box(50, 50, 50, 50, "%") | {"isLinked": True},
        "__globals__": {**G("background_color", "primary"), **G("border_color", "primary")},
    }, inner=True)
    return contenitore([numero, testo(p(t), size=16, size_m=16)], {
        "content_width": "full", "flex_direction": "column", "flex_align_items": "flex-start",
        "flex_gap": gap(14), "padding": box(0, 0, 0, 0),
    }, inner=True)


obiettivi = sezione([
    titolo("Obiettivi", margine=12),
    griglia([passo(i, t) for i, t in enumerate(OBIETTIVI, 1)], 4, 2, 1, 1, 2, 4),
], sfondo="bianco")

# ---------------------------------------------------------------- 4. SOTTOMISURE 4.1 E 4.2
INVESTIMENTI = ["macchine e attrezzature", "strutture zootecniche e depositi", "recinzioni",
                "miglioramento dei pascoli", "produzione e conservazione dei foraggi", "gestione delle risorse idriche"]


def scheda(figli):
    return contenitore(figli, {
        "content_width": "full", "flex_direction": "column", "flex_gap": gap(14),
        "padding": box(32, 32, 30, 32), "padding_mobile": box(26, 22, 24, 22),
        "background_background": "classic", "background_color": "#FFFFFF",
        "border_radius": box(28, 28, 28, 28) | {"isLinked": True},
    }, inner=True)


sottomisure = sezione([
    griglia([
        scheda([
            titolo("Sottomisura 4.1 – Investimenti nelle aziende agricole", "h3", 21, 19),
            testo(p("Le aziende aderenti hanno completato i propri interventi di miglioramento aziendale:"), 16, 16),
            elenco(INVESTIMENTI, 16),
            testo(p("Questi investimenti aumentano la capacità produttiva, l'efficienza e l'autosufficienza "
                    "alimentare degli allevamenti."), 16, 16),
        ]),
        scheda([
            titolo("Sottomisura 4.2 – Trasformazione e commercializzazione", "h3", 21, 19),
            testo(p("Sono state completate le opere e le dotazioni per adeguare la macellazione, la lavorazione, "
                    "la conservazione e la commercializzazione della carne bovina. Rientrano qui anche i sistemi "
                    "che tengono separate e tracciabili le produzioni biologiche."), 16, 16),
        ]),
    ], 2, 2, 1, 1, 1, 2),
])

# ---------------------------------------------------------------- 5. LA NUOVA STALLA
stalla = sezione([
    colonna_testo([
        titolo("La nuova stalla per l'ingrasso biologico"),
        testo(p("È stata ultimata una nuova stalla dedicata alla linea biologica. Può ospitare 150 vitelli per "
                "ciclo, fino a 450 capi all'anno a pieno regime. Il comparto biologico è gestito da ARBOBIO "
                "Società Agricola s.s., interamente controllata dalla Cooperativa Produttori Arborea. ARBOBIO "
                "tiene l'allevamento biologico distinto da quello convenzionale e applica le procedure di "
                "certificazione e rintracciabilità.")),
    ]),
], sfondo="bianco")

# ---------------------------------------------------------------- 6. ACCORDI DI FILIERA
accordi = sezione([
    titolo("Accordi di filiera", bianco=True, centrato=True),
    testo(p("La Cooperativa e gli allevatori partecipanti hanno firmato contratti di fornitura della durata di "
            "sette anni, che garantiscono continuità e stabilità ai rapporti di filiera."),
          colore=SABBIA, centrato=True, larghezza=600),
], sfondo="campagna", centrato=True)
accordi["elements"][1]["settings"]["__globals__"] = G("text_color", "f929e7e")

# ---------------------------------------------------------------- 7. RISULTATI ATTESI
RISULTATI = ["aumentare la quota di carne biologica sul totale prodotto dalla filiera",
             "far crescere le vendite nel punto vendita della cooperativa",
             "dare alle aziende più foraggi prodotti in proprio, una gestione degli allevamenti più efficiente "
             "e conferimenti programmati"]

risultati = sezione([
    colonna_testo([
        titolo("Risultati attesi"),
        testo(p("A pieno regime, il progetto punta a:")),
        elenco(RISULTATI),
    ]),
])

# ---------------------------------------------------------------- 8. QUADRO ECONOMICO
quadro = sezione([
    titolo("Quadro economico di riferimento", margine=12),
    widget("html", {"html": QUADRO}),
], sfondo="bianco")

modello = {
    "version": "0.4",
    "title": "Progetti — Bovino da carne nato e allevato in Sardegna v2",
    "type": "page",
    "page_settings": {},
    "content": [copertina, progetto, obiettivi, sottomisure, stalla, accordi, risultati, quadro],
}
out = SITO / "elementor/pif-bovino-sardegna_v2.json"
out.write_text(json.dumps(modello, ensure_ascii=False, indent=1), encoding="utf-8")
print("ok:", out.name, out.stat().st_size // 1024, "KB")
