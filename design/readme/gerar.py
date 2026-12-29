"""Gera as artes do README em docs/readme/.

Uso:  pip install pillow fonttools brotli
      python design/readme/gerar.py            (tudo)
      python design/readme/gerar.py abertura   (so uma peca)

Os numeros vem das telas de demonstracao em design/readme/telas/.
As linhas de reserva e patrimonio da abertura sao ficticias.
"""
import base64, io
from pathlib import Path
from fontTools import subset
from fontTools.ttLib import TTFont
from fontTools.varLib import instancer
from PIL import Image, ImageDraw, ImageEnhance, ImageFilter

AQUI = Path(__file__).parent
SAIDA = AQUI.parent.parent / "docs" / "readme"
SAIDA.mkdir(parents=True, exist_ok=True)

PRETO, PAPEL, VERDE = "#030303", "#F2E7C8", "#21D660"
CORAL, CIANO, OURO, ROXO = "#FF8995", "#6CB7E2", "#EAB651", "#A789EA"
CINZA, SOMBRA = "#8C8A82", "#1B1C1A"

FONTES = {
    "T": ("archivo.woff2", {"wdth": 62, "wght": 900}, "900"),
    "G": ("geist.woff2", {"wght": (400, 700)}, "400 700"),
    "M": ("jetbrains.woff2", {"wght": 500}, "500"),
}


def fonte(sigla, texto):
    arq, eixos, peso = FONTES[sigla]
    f = instancer.instantiateVariableFont(TTFont(AQUI / "fonts" / arq), eixos)
    o = subset.Options()
    o.flavor = "woff2"
    s = subset.Subsetter(o)
    s.populate(text=texto + " ")
    s.subset(f)
    f.flavor = "woff2"
    b = io.BytesIO()
    f.save(b)
    d = base64.b64encode(b.getvalue()).decode()
    return (f"@font-face{{font-family:{sigla};font-weight:{peso};font-display:swap;"
            f"src:url(data:font/woff2;base64,{d}) format('woff2')}}")


def salvar(nome, w, h, rotulo, css, corpo, raio=20):
    # so os caracteres que aparecem no corpo entram nas fontes
    usados = "".join(sorted(set(corpo + rotulo)))
    fontes = "".join(fonte(s, usados) for s in FONTES if f'class="{s}' in corpo)
    svg = (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" role="img" aria-label="{rotulo}">'
           f"<title>{rotulo}</title><style>{fontes}"
           ".T{font-family:T,Impact,sans-serif;font-weight:900;word-spacing:.09em}.G{font-family:G,system-ui,sans-serif}"
           ".M{font-family:M,monospace;font-weight:500}.b{font-weight:600}.e{text-anchor:end}.c{text-anchor:middle}"
           f"{css}@media (prefers-reduced-motion:reduce){{*{{animation:none!important}}}}</style>"
           f'<clipPath id="q"><rect width="{w}" height="{h}" rx="{raio}"/></clipPath><g clip-path="url(#q)">'
           f'<rect width="{w}" height="{h}" fill="{PRETO}"/>{corpo}</g></svg>')
    (SAIDA / nome).write_text(svg, encoding="utf-8")


# ---------- mascote, redesenhado sobre a tela Visao geral ampliada ----------
GATO = ("M322 262Q326 238 344 252L440 376Q458 388 478 376L543 317Q560 305 567 328L585 400"
        "C628 420 655 455 665 501C690 514 701 528 697 545C685 600 650 640 580 653"
        "C598 668 627 672 633 690C626 712 540 728 480 722C340 712 254 620 252 520"
        "C252 470 270 435 294 408Z")


def gato(cx, cy, r, olho="olho"):
    k = r / 335
    return (f'<g transform="translate({cx} {cy}) scale({k:.4f}) translate(-472 -480)">'
            f'<circle cx="472" cy="480" r="430" fill="#08140C" stroke="#1D5A37" stroke-width="5"/>'
            f'<circle cx="472" cy="480" r="335" fill="{PAPEL}"/>'
            f'<path d="{GATO}" fill="#0C0E10"/>'
            f'<path d="M572 492Q608 512 650 494" fill="none" stroke="#2E5A40" stroke-width="6" stroke-linecap="round"/>'
            f'<g class="{olho}" style="transform-box:fill-box;transform-origin:center">'
            f'<path d="M566 482Q600 442 656 490Q604 530 566 482Z" fill="{VERDE}"/>'
            f'<ellipse cx="613" cy="485" rx="7" ry="20" fill="#0C0E10"/></g></g>')


def estrelas(w, h, n, semente=7):
    v, out = semente, []
    for i in range(n):
        v = (v * 16807) % 2147483647
        x = v % w
        v = (v * 16807) % 2147483647
        y = v % h
        out.append(f'<circle cx="{x}" cy="{y}" r="{1 + (i % 3) * .5}" fill="{PAPEL}" opacity="{.12 + (i % 4) * .07:.2f}"/>')
    return "".join(out)


def serrilha(x, y, w, passo=16, alt=9):
    n = int(w // passo)
    p = w / n
    return "".join(f"L{x + w - p * (i + .5):.1f} {y + alt}L{x + w - p * (i + 1):.1f} {y}" for i in range(n))


# ---------- 1. abertura ----------
def abertura():
    linhas = [
        ("0112 CRED SAL 004417 EMPRESA", "8.400,00C", "Salário", "Entrada", "8.400,00", VERDE),
        ("0312 CPA DEB VISA IFD*PEDIDO", "42,81D", "iFood Pedido", "Gasto", "−42,81", CORAL),
        ("1012 DEB AUT 0031 ENEL DISTR", "238,40D", "Enel Energia", "Conta", "−238,40", CIANO),
        ("2012 TRANSF PROG RESERVA 03", "400,00D", "Viagem de férias", "Reserva", "−400,00", OURO),
        ("2112 APLIC RV 7730 CORRET", "500,00D", "Renda variável", "Patrimônio", "−500,00", ROXO),
    ]
    x0, larg, y0, alt = 372, 588, 372, 60
    ox, oy = 170 + 145 * 150 / 335, 528 + 6 * 150 / 335
    css, crus, lidos = "", "", ""
    T = 12
    css += (f"svg{{--t:{T}s}}"
            ".olho{animation:olho var(--t) infinite}"
            "@keyframes olho{0%,3%{transform:scaleY(0)}6%,46%{transform:scaleY(1)}48%{transform:scaleY(.05)}50%,94%{transform:scaleY(1)}98%,100%{transform:scaleY(0)}}"
            ".facho{opacity:.0;animation:facho var(--t) infinite}")
    import math
    ang = [math.degrees(math.atan2(y0 + alt * (i + .5) - oy, x0 + 60 - ox)) for i in range(5)]
    marcos = [10, 18, 26, 34, 42]
    kf = f"0%,5%{{opacity:0;transform:rotate({ang[0]:.1f}deg)}}"
    for m, a in zip(marcos, ang):
        kf += f"{m - 2}%,{m + 3}%{{opacity:.75;transform:rotate({a:.1f}deg)}}"
    kf += f"50%,100%{{opacity:0;transform:rotate({ang[-1]:.1f}deg)}}"
    css += f".facho{{transform-origin:{ox:.1f}px {oy:.1f}px}}@keyframes facho{{{kf}}}"
    for i, (cru, vcru, nome, cat, val, cor) in enumerate(linhas):
        y = y0 + alt * i
        crus += (f'<text class="M" x="{x0 + 22}" y="{y + 38}" font-size="21" fill="#6E6D67">{cru}</text>'
                 f'<text class="M e" x="{x0 + larg - 22}" y="{y + 38}" font-size="21" fill="#6E6D67">{vcru}</text>')
        lp = {"Patrimônio": 142, "Reserva": 112, "Entrada": 110}.get(cat, 92)
        lidos += (f'<g class="l l{i}"><rect x="{x0}" y="{y}" width="{larg}" height="{alt}" fill="{PAPEL}"/>'
                  f'<rect x="{x0}" y="{y}" width="10" height="{alt}" fill="{cor}"/>'
                  f'<text class="G b" x="{x0 + 28}" y="{y + 40}" font-size="27" fill="#0B0C0B">{nome}</text>'
                  f'<rect x="{x0 + 262}" y="{y + 11}" width="{lp}" height="38" rx="19" fill="{cor}"/>'
                  f'<text class="G b c" x="{x0 + 262 + lp / 2}" y="{y + 38}" font-size="24" fill="#0B0C0B">{cat}</text>'
                  f'<text class="G b e" x="{x0 + larg - 22}" y="{y + 40}" font-size="27" fill="#0B0C0B">{val}</text></g>')
        m = marcos[i]
        css += (f".l{i}{{animation:l{i} var(--t) infinite}}@keyframes l{i}"
                f"{{0%,{m - 2}%{{opacity:0}}{m}%,93%{{opacity:1}}98%,100%{{opacity:0}}}}")
    fim = y0 + alt * 5
    corpo = (estrelas(1000, 720, 60) +
             f'<text class="T" x="40" y="172" font-size="172" fill="{PAPEL}" textLength="920" lengthAdjust="spacingAndGlyphs">SEU EXTRATO,</text>'
             f'<text class="T" x="40" y="330" font-size="172" fill="{VERDE}">ÀS CLARAS.</text>'
             f'<path d="M{x0} {y0}H{x0 + larg}V{fim}{serrilha(x0, fim, larg)}Z" fill="{SOMBRA}"/>'
             + crus + lidos + gato(170, 528, 112) +
             "")
    # o disco usa raio 112; o facho nasce no olho
    k = 112 / 335
    ox2, oy2 = 170 + 145 * k, 528 + 6 * k
    css = css.replace(f"{ox:.1f}px {oy:.1f}px", f"{ox2:.1f}px {oy2:.1f}px")
    corpo += (f'<defs><linearGradient id="f" gradientUnits="userSpaceOnUse" x1="{ox2:.1f}" x2="960" y1="0" y2="0">'
              f'<stop stop-color="{VERDE}"/><stop offset=".19" stop-color="{VERDE}" stop-opacity=".8"/><stop offset=".22" stop-color="{VERDE}" stop-opacity=".22"/><stop offset="1" stop-color="{VERDE}" stop-opacity=".05"/></linearGradient></defs>'
              f'<path class="facho" d="M{ox2:.1f} {oy2:.1f}L960 {oy2 - 62:.1f}V{oy2 + 62:.1f}Z" fill="url(#f)"/>')
    salvar("abertura.svg", 1000, 720,
           "Seu extrato, às claras. O gato Zeno abre o olho e um facho verde lê cinco linhas do extrato, que ganham nome, categoria e cor.",
           css, corpo, 24)


# ---------- 2. navegacao ----------
def navegacao():
    for arq, txt, fundo in [("nav-telas", "TELAS", VERDE), ("nav-leitura", "LEITURA", PAPEL),
                            ("nav-planos", "PLANOS", PAPEL), ("nav-stack", "STACK", PAPEL)]:
        d = "M8 0H232Q240 0 240 8V26A10 10 0 0 0 240 46V64Q240 72 232 72H8Q0 72 0 64V46A10 10 0 0 0 0 26V8Q0 0 8 0Z"
        usados = fonte("T", txt)
        (SAIDA / f"{arq}.svg").write_text(
            f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 240 72" role="img" aria-label="{txt}"><style>{usados}</style>'
            f'<path d="{d}" fill="{PRETO}"/><path d="{d}" fill="{fundo}" transform="translate(3 3) scale(.975 .917)"/>'
            f'<text x="120" y="50" text-anchor="middle" font-family="T,Impact,sans-serif" font-weight="900" font-size="42" fill="{PRETO}">{txt}</text></svg>',
            encoding="utf-8")


# ---------- 3a. importar: tres arquivos passam pela fresta ----------
def importar():
    css = (".a{animation:cai 7s infinite cubic-bezier(.6,0,.3,1)}.a1{animation-delay:.35s}.a2{animation-delay:.7s}"
           "@keyframes cai{0%{transform:translateY(-60px);opacity:0}12%,32%{transform:none;opacity:1}"
           "50%{transform:translateY(190px);opacity:1}50.1%,100%{transform:translateY(190px);opacity:0}}"
           ".r{animation:sai 7s infinite cubic-bezier(.2,.8,.2,1)}"
           "@keyframes sai{0%,48%{transform:translateY(-190px)}66%,94%{transform:none}100%{transform:translateY(-190px)}}"
           ".g{animation:g 7s infinite}@keyframes g{0%,34%{opacity:.35}46%,70%{opacity:1}100%{opacity:.35}}"
           "@media (prefers-reduced-motion:reduce){.a{transform:translateY(-8px)}}")
    arqs = ""
    for i, (n, d) in enumerate([("PDF", "de 7 bancos"), ("CSV", "de outros"), ("OFX", "de outros")]):
        x = 60 + i * 180
        arqs += (f'<g class="a a{i}"><path d="M{x} 40H{x + 118}L{x + 156} 78V220H{x}Z" fill="{PAPEL}"/>'
                 f'<path d="M{x + 118} 40V78H{x + 156}Z" fill="#C9BE9F"/>'
                 f'<text class="T" x="{x + 18}" y="150" font-size="66" fill="{PRETO}">{n}</text>'
                 f'<text class="G" x="{x + 12}" y="194" font-size="24" fill="#33322C">{d}</text></g>')
    molde = "".join(f'<path d="M{60 + i * 180} 40H{178 + i * 180}L{216 + i * 180} 78V220H{60 + i * 180}Z" fill="#0D0F0D" stroke="#34362F" stroke-width="2" stroke-dasharray="8 7"/>' for i in range(3))
    molde += "".join(f'<rect x="60" y="{292 + i * 56}" width="516" height="48" rx="8" fill="#0D0F0D" stroke="#34362F" stroke-width="2" stroke-dasharray="8 7"/>' for i in range(3))
    linhas = ""
    for i, (n, v, c) in enumerate([("Aluguel", "−2.350,00", CIANO), ("Supermercado Zona Sul", "−680,35", CORAL), ("Salário", "8.400,00", VERDE)]):
        y = 292 + i * 56
        linhas += (f'<rect x="60" y="{y}" width="516" height="48" rx="8" fill="#121412"/><circle cx="86" cy="{y + 24}" r="8" fill="{c}"/>'
                   f'<text class="G" x="108" y="{y + 33}" font-size="26" fill="{PAPEL}">{n}</text>'
                   f'<text class="G b e" x="556" y="{y + 33}" font-size="26" fill="{c}">{v}</text>')
    corpo = (f'<clipPath id="ci"><rect y="0" width="1000" height="256"/></clipPath><clipPath id="cj"><rect y="268" width="1000" height="230"/></clipPath>'
             f'{molde}<g clip-path="url(#ci)">{arqs}</g><g clip-path="url(#cj)"><g class="r">{linhas}</g></g>'
             f'<rect x="40" y="254" width="556" height="14" rx="7" fill="#183B25"/><rect class="g" x="40" y="254" width="556" height="14" rx="7" fill="{VERDE}"/>'
             f'<text class="T" x="650" y="128" font-size="80" fill="{PAPEL}">ENTRA</text><text class="T" x="650" y="200" font-size="80" fill="{PAPEL}">ARQUIVO.</text>'
             f'<text class="T" x="650" y="346" font-size="80" fill="{VERDE}">SAI</text><text class="T" x="650" y="410" font-size="70" fill="{VERDE}">LINHA LIDA.</text>')
    salvar("importar.svg", 1000, 490, "Arquivos PDF, CSV e OFX atravessam uma fresta de luz e saem como linhas com nome, cor e valor.", css, corpo)


# ---------- 3b. categorizar: area proporcional ao gasto ----------
def categorizar():
    total = 6577.14
    dados = [("Contas", 3318.39, CIANO), ("Mercado", 1849.94, "#16F0C6"), ("Transporte", 413.28, "#70DBF4"),
             ("Restaurantes", 387.10, CORAL), ("Saúde", 251.04, "#61A6F8")]
    outros = total - sum(d[1] for d in dados)
    br = lambda v: f"{v:,.2f}".replace(",", "_").replace(".", ",").replace("_", ".")
    X, Y, W, H, gap = 40, 150, 920, 400, 6
    blocos = []
    w1, w2 = W * dados[0][1] / total, W * dados[1][1] / total
    blocos.append((X, Y, w1 - gap, H, *dados[0]))
    blocos.append((X + w1, Y, w2 - gap, H, *dados[1]))
    xr, wr = X + w1 + w2, W - w1 - w2
    resto = sum(d[1] for d in dados[2:]) + outros
    y = Y
    for n, v, c in dados[2:] + [("+3 categorias", outros, PAPEL)]:
        h = H * v / resto
        blocos.append((xr, y, wr, h - gap, n, v, c))
        y += h
    base = cor = ""
    for x, yy, w, h, n, v, c in blocos:
        base += f'<rect x="{x:.1f}" y="{yy:.1f}" width="{w:.1f}" height="{h:.1f}" fill="#20211F"/>'
        cor += f'<rect x="{x:.1f}" y="{yy:.1f}" width="{w:.1f}" height="{h:.1f}" fill="{c}"/>'
        if w > 220:
            cor += (f'<text class="T" x="{x + 22:.1f}" y="{yy + 86:.1f}" font-size="{92 if w > 400 else 57}" fill="{PRETO}">{n.upper()}</text>'
                    f'<text class="G b" x="{x + 22:.1f}" y="{yy + h - 28:.1f}" font-size="34" fill="{PRETO}">R$ {br(v)}</text>'
                    f'<text class="G" x="{x + 22:.1f}" y="{yy + h - 72:.1f}" font-size="28" fill="{PRETO}">{v / total * 100:.0f}%</text>')
        else:
            cor += f'<text class="G b" x="{x + 14:.1f}" y="{yy + h / 2 + 9:.1f}" font-size="25" fill="{PRETO}">{n}</text>'
    css = ("#v{animation:v 9s infinite cubic-bezier(.5,0,.2,1)}@keyframes v{0%,6%{transform:translateX(-960px)}40%,92%{transform:none}100%{transform:translateX(-960px)}}"
           ".z{animation:z 9s infinite cubic-bezier(.5,0,.2,1)}@keyframes z{0%,6%{transform:translateX(-960px);opacity:1}40%{transform:none;opacity:1}44%,100%{transform:none;opacity:0}}@media (prefers-reduced-motion:reduce){.z{opacity:0}}")
    corpo = (f'<clipPath id="k"><rect id="v" x="0" y="140" width="960" height="420"/></clipPath>'
             f'<text class="T" x="40" y="104" font-size="84" fill="{PAPEL}">27 LINHAS, 8 CATEGORIAS.</text>'
             f'{base}<g clip-path="url(#k)">{cor}</g><rect class="z" x="954" y="140" width="8" height="414" rx="4" fill="{VERDE}"/>')
    salvar("categorizar.svg", 1000, 590, "Mapa de áreas dos gastos do mês: Contas 50%, Mercado 28%, Transporte, Restaurantes, Saúde e mais três categorias.", css, corpo)


# ---------- 3c. perguntar: 29 movimentacoes, 5 acendem, uma resposta ----------
def perguntar():
    acesos = {4, 9, 13, 20, 26}
    pts = ""
    for i in range(29):
        x, y = 66 + (i % 10) * 44, 236 + (i // 10) * 44
        pts += f'<circle cx="{x}" cy="{y}" r="13" fill="#2C2E2B"/>'
        if i in acesos:
            pts += f'<circle class="p" cx="{x}" cy="{y}" r="13" fill="{VERDE}"/>'
    css = (".p{animation:p 8s infinite}@keyframes p{0%,14%{opacity:0}24%,94%{opacity:1}100%{opacity:0}}"
           ".q{animation:q 8s infinite}@keyframes q{0%{opacity:0;transform:translateY(12px)}5%,95%{opacity:1;transform:none}100%{opacity:0}}"
           ".s{animation:s 8s infinite cubic-bezier(.2,.8,.2,1)}@keyframes s{0%,30%{opacity:0;transform:translateX(-24px)}40%,95%{opacity:1;transform:none}100%{opacity:0}}")
    corpo = (f'<g class="q"><rect x="340" y="36" width="620" height="76" rx="26" fill="{VERDE}"/>'
             f'<text class="G b c" x="650" y="84" font-size="30" fill="{PRETO}">quanto gastei com mercado esse mês?</text></g>'
             f'<text class="G" x="50" y="196" font-size="27" fill="#B9B4A2">29 movimentações, 5 de mercado</text>{pts}'
             f'<g class="s"><text class="T" x="530" y="290" font-size="118" fill="{PAPEL}" textLength="430" lengthAdjust="spacingAndGlyphs">R$ 1.691,43</text>'
             f'<text class="G" x="532" y="344" font-size="27" fill="#B9B4A2">Maior: Supermercado Zona Sul</text></g>'
             f'<path d="M40 392H960" stroke="#2C2E2B" stroke-width="2"/>'
             f'<text class="G" x="50" y="438" font-size="27" fill="{PAPEL}">O valor vem dos lançamentos. O modelo só ajuda a redigir.</text>')
    salvar("perguntar.svg", 1000, 474, "Pergunta: quanto gastei com mercado esse mês? De 29 movimentações, 5 acendem e somam R$ 1.691,43.", css, corpo)


# ---------- 3d. planejar: a iris do mes ----------
def planejar():
    import math
    total = 9650.0
    fatias = [("Contas fixas", 3526.09, "37%", CIANO), ("Gastos variáveis", 3364.14, "35%", CORAL),
              ("Reservas", 800.0, "8%", OURO), ("Disponível", 1959.77, "20%", VERDE)]
    cx, cy, r = 250, 250, 160
    C = 2 * math.pi * r
    ac, aneis, leg, css = 0, "", "", ""
    for i, (n, v, p, c) in enumerate(fatias):
        f = v / total
        aneis += (f'<g transform="rotate({ac * 360 - 90:.2f} {cx} {cy})"><circle class="f f{i}" cx="{cx}" cy="{cy}" r="{r}" fill="none" stroke="{c}" '
                  f'stroke-width="74" stroke-dasharray="{C * f - 6:.1f} {C:.1f}"/></g>')
        css += f".f{i}{{animation:f{i} 9s infinite cubic-bezier(.4,0,.2,1)}}@keyframes f{i}{{0%,{4 + i * 8}%{{stroke-dasharray:0 {C:.1f};opacity:0}}{5 + i * 8}%{{opacity:1}}{13 + i * 8}%,94%{{stroke-dasharray:{C * f - 6:.1f} {C:.1f};opacity:1}}100%{{stroke-dasharray:{C * f - 6:.1f} {C:.1f};opacity:0}}}}"
        y = 172 + i * 78
        val = f"{v:,.2f}".replace(",", "_").replace(".", ",").replace("_", ".")
        leg += (f'<rect x="520" y="{y - 30}" width="8" height="46" fill="{c}"/><text class="G" x="546" y="{y}" font-size="29" fill="{PAPEL}">{n}</text>'
                f'<text class="G b e" x="960" y="{y}" font-size="29" fill="{c}">{val}</text>'
                f'<path d="M520 {y + 30}H960" stroke="#232522" stroke-width="2"/>')
        ac += f
    css += (".pu{transform-origin:250px 250px;animation:pu 9s infinite}@keyframes pu{0%,100%{transform:scaleX(2.6)}40%,92%{transform:none}}")
    corpo = (f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="none" stroke="#1B1D1B" stroke-width="74"/>{aneis}'
             f'<path class="pu" d="M250 150Q292 250 250 350Q208 250 250 150Z" fill="{PAPEL}"/>'
             f'<text class="T" x="518" y="102" font-size="57" fill="{PAPEL}">ENTRARAM 9.650,00</text>{leg}')
    salvar("planejar.svg", 1000, 500, "Anel em forma de íris divide R$ 9.650,00 de entradas em contas fixas, gastos variáveis, reservas e disponível.", css, corpo)


# ---------- 4. rodape ----------
def rodape():
    css = (".fe{animation:fe 9s infinite}@keyframes fe{0%,30%{transform:scaleY(1)}42%,92%{transform:scaleY(0)}100%{transform:scaleY(1)}}"
           ".lu{animation:lu 9s infinite}@keyframes lu{0%,28%{opacity:.5}42%,92%{opacity:0}100%{opacity:.5}}"
           "@media (prefers-reduced-motion:reduce){.fe{transform:scaleY(0)}.lu{opacity:0}}")
    k = 112 / 335
    ox, oy = 826 + 145 * k, 180 + 6 * k
    corpo = (estrelas(1000, 360, 50, 11) +
             gato(826, 180, 112, "fe") +
             f'<path class="lu" d="M{ox:.1f} {oy:.1f}L1000 {oy - 60:.1f}V{oy + 60:.1f}Z" fill="{VERDE}"/>'
             f'<text class="T" x="40" y="168" font-size="122" fill="{PAPEL}">MÊS LIDO.</text>'
             f'<text class="T" x="40" y="264" font-size="76" fill="{VERDE}">PODE APAGAR A LUZ.</text>'
             f'<text class="G" x="42" y="322" font-size="26" fill="#B9B4A2">Zeno, da Gestão Ativa</text>')
    salvar("rodape.svg", 1000, 360, "Mês lido. Pode apagar a luz. O gato Zeno fecha o olho e o facho verde some.", css, corpo, 24)


# ---------- telas ----------
def tela(n):
    return Image.open(AQUI / "telas" / f"{n}.webp").convert("RGB")


def recorte(n, caixa, saida, larg=None, q=86):
    im = tela(n).crop(caixa) if caixa else tela(n)
    if larg:
        im = im.resize((larg, round(im.height * larg / im.width)), Image.LANCZOS)
    im.save(SAIDA / f"{saida}.webp", quality=q, method=6)


def varredura(caixa, saida, larg):
    """A luz desce pela tela real: antes dela, cinza e desfocado; depois, cor."""
    im = tela("transacoes").crop(caixa)
    im = im.resize((larg, round(im.height * larg / im.width)), Image.LANCZOS)
    esc = ImageEnhance.Brightness(im.convert("L").filter(ImageFilter.GaussianBlur(2.2)).convert("RGB")).enhance(.85)
    q, dur, n = [esc], [700], 26
    for i in range(1, n + 1):
        t = i / n
        y = int(im.height * (t * t * (3 - 2 * t)))
        f = esc.copy()
        f.paste(im.crop((0, 0, im.width, y)), (0, 0))
        if y < im.height:
            ImageDraw.Draw(f).rectangle((0, y - 3, im.width, y), fill=VERDE)
        q.append(f)
        dur.append(70)
    dur[-1] = 4200
    q[0].save(SAIDA / f"{saida}.webp", save_all=True, append_images=q[1:], duration=dur, loop=0, quality=74, method=4)
    im.save(SAIDA / f"{saida}-parada.webp", quality=86, method=6)


def telas():
    varredura((0, 0, 2000, 1250), "transacoes", 1200)
    varredura((340, 485, 1330, 1250), "transacoes-celular", 780)
    recortes()


def recortes():
    recorte("visao-geral", None, "visao-geral", 1600)
    recorte("visao-geral", (330, 22, 900, 1010), "visao-geral-celular")
    recorte("zeno", (0, 0, 2000, 540), "zeno", 1600)
    recorte("zeno", (640, 50, 1670, 520), "zeno-celular")
    recorte("planejamento", (340, 620, 888, 890), "planejamento", 960)
    recorte("patrimonio", (1452, 662, 1950, 908), "patrimonio", 960)
    recorte("landing-abertura", None, "landing-abertura", 1600)
    recorte("landing-leitura", None, "landing-leitura", 1600)
    recorte("free-dashboard", None, "free-dashboard", 1600)


if __name__ == "__main__":
    import sys
    for f in (abertura, navegacao, importar, categorizar, perguntar, planejar, rodape, telas, recortes):
        if (len(sys.argv) < 2 and f is not recortes) or f.__name__ in sys.argv[1:]:
            f()
    tot = 0
    for p in sorted(SAIDA.iterdir()):
        tot += p.stat().st_size
        print(f"{p.stat().st_size / 1024:8.1f} KB  {p.name}")
    print(f"{tot / 1024:8.1f} KB  total")
