"""Mapa de slugs e ancoras por idioma (fonte unica para o gerador, o QA e os redirects).

Os templates de src/ continuam com os caminhos e ancoras em PT (fonte da verdade). O gerador traduz,
por idioma, (a) cada segmento de caminho e (b) cada id/ancora de navegacao. O PT nao muda.
"""
import posixpath
import re

# segmento de caminho PT -> {en, es}. Segmentos fora do mapa ficam iguais nos 3 idiomas (crm, marketing, hr, ai, finance).
SLUG_MAP = {
    "plataforma":   {"en": "platform",     "es": "plataforma"},
    "educacao":     {"en": "education",    "es": "educacion"},
    "finance":      {"en": "finance",      "es": "finanzas"},
    "hr":           {"en": "hr",           "es": "rrhh"},
    "ai":           {"en": "ai",           "es": "ia"},
    "integracoes":  {"en": "integrations", "es": "integraciones"},
    "solucoes":     {"en": "solutions",    "es": "soluciones"},
    "por-setor":    {"en": "by-industry",  "es": "por-sector"},
    "por-funcao":   {"en": "by-function",  "es": "por-funcion"},
    "por-objetivo": {"en": "by-goal",      "es": "por-objetivo"},
    "por-porte":    {"en": "by-size",      "es": "por-tamano"},
    "consultoria":  {"en": "consulting",   "es": "consultoria"},
    "sobre":        {"en": "about",        "es": "acerca-de"},
    "clientes":     {"en": "customers",    "es": "clientes"},
    "contato":      {"en": "contact",      "es": "contacto"},
    "obrigado.html": {"en": "thank-you.html", "es": "gracias.html"},
}

# id/ancora de navegacao em PT -> {en, es}. Ids tecnicos (siteHeader, navToggle, drawer*, acc*, f-*, gradA, founding, logos, faq, demo) ficam como estao.
ANCHOR_MAP = {
    "educacao": ("education", "educacion"), "porte": ("size", "tamano"), "objetivo": ("goal", "objetivo"),
    "funcao": ("function", "funcion"), "startups": ("startups", "startups"), "crescer": ("grow", "crecer"),
    "comercial": ("sales", "comercial"), "visibilidade": ("visibility", "visibilidad"), "pessoas": ("people", "personas"),
    "operacoes": ("operations", "operaciones"), "midmarket": ("midmarket", "midmarket"), "governanca": ("governance", "gobernanza"),
    "global": ("global", "global"), "financeiro": ("finance", "finanzas"), "expandir": ("expand", "expandir"),
    "esporte": ("sports", "deporte"), "enterprise": ("enterprise", "enterprise"), "digitalizar": ("digitalize", "digitalizar"),
    "dados": ("data", "datos"), "custo": ("cost", "costos"), "consolidar": ("consolidate", "consolidar"),
    "integracoes": ("integrations", "integraciones"), "conteudo": ("content", "contenido"), "ia": ("ai", "ia"),
    "recursos": ("features", "recursos"), "problema": ("problem", "problema"), "plataforma": ("platform", "plataforma"),
    "modulos": ("modules", "modulos"), "consultoria": ("consulting", "consultoria"), "camada": ("layer", "capa"),
    "metodo": ("method", "metodo"), "formulario": ("form", "formulario"), "visao-360": ("view-360", "vision-360"),
    "turismo": ("tourism", "turismo"), "time": ("team", "equipo"), "tecnologia": ("technology", "tecnologia"),
    "registro": ("record", "registro"), "rede": ("network", "red"), "quando": ("when", "cuando"),
    "praticas": ("practices", "practicas"), "perguntas": ("questions", "preguntas"), "panorama": ("overview", "panorama"),
    "outros": ("others", "otros"), "origem": ("origin", "origen"), "jornada": ("journey", "recorrido"),
    "implantacao": ("implementation", "implementacion"), "fronteira": ("boundary", "frontera"), "fluxo": ("flow", "flujo"),
    "eixos": ("paths", "ejes"), "contratacao": ("engagement", "contratacion"), "confianca": ("trust", "confianza"),
    "caixa": ("cash", "caja"), "atribuicao": ("attribution", "atribucion"),
    # ids de secao que nao sao alvo de href mas sao conteudo (nao tecnicos)
    "para-quem": ("who-its-for", "para-quien"), "por-que": ("why", "por-que"), "status": ("status", "estado"),
    "setor": ("industry", "sector"), "adocao": ("adoption", "adopcion"), "comparativo": ("comparison", "comparativo"),
    "ai": ("ai", "ia"), "solucoes": ("solutions", "soluciones"), "clientes": ("customers", "clientes"),
}
ANCHORS = {k: {"pt": k, "en": v[0], "es": v[1]} for k, v in ANCHOR_MAP.items()}


def seg(s, lang):
    return s if lang == "pt" or s not in SLUG_MAP else SLUG_MAP[s][lang]


def tr_rel(rel, lang):
    """Caminho de saida de uma pagina de src/ (ex. plataforma/educacao/index.html) no idioma."""
    return "/".join(seg(p, lang) for p in rel.split("/"))


def anchor(a, lang):
    return ANCHORS[a][lang] if a in ANCHORS else a


def inverse_rel(rest, lang):
    """Caminho traduzido -> caminho PT (para o QA)."""
    inv = {v[lang]: k for k, v in SLUG_MAP.items()} if lang != "pt" else {}
    return "/".join(inv.get(p, p) for p in rest.split("/"))


def old_to_new_redirects(pages, base_langs=("en", "es")):
    """[(de, para)] dos caminhos antigos (PT slugs sob /en/ e /es/) para os novos."""
    out = []
    for lang in base_langs:
        for rel in pages:
            new = tr_rel(rel, lang)
            if new == rel:
                continue
            f = lambda r: "/%s/%s" % (lang, r[:-len("index.html")] if r.endswith("index.html") else r)
            out.append((f(rel), f(new)))
    # mais especifico (mais longo) primeiro
    return sorted(out, key=lambda x: (-len(x[0]), x[0]))
