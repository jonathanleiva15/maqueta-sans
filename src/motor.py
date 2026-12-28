# Motor común de las fuentes que dibujan pantallas a partir de texto.
#
# Cómo funciona: cada renglón se dibuja solo. La primera letra se convierte en un fondo del ancho de la tarjeta más un
# marcador; de ahí en más, cada letra mira a la anterior para saber en qué lugar está (etiqueta, valor, botón...) y
# cambia por su versión de ese lugar. Las letras miden cero y se enganchan una a la otra, así las columnas caen siempre
# en el mismo sitio sin importar el largo del texto. Todo va en "ccmp", que ningún navegador apaga.
import math, os, re
from fontTools.ttLib import TTFont
from fontTools.varLib import instancer
from fontTools.fontBuilder import FontBuilder
from fontTools.pens.ttGlyphPen import TTGlyphPen
from fontTools.pens.transformPen import TransformPen
from fontTools.pens.recordingPen import DecomposingRecordingPen
from fontTools.feaLib.builder import addOpenTypeFeaturesFromString

AQUI = os.path.dirname(os.path.abspath(__file__))
IDIOMA = os.environ.get('IDIOMA', 'es')   # las palabras que entiende y escribe la fuente: es o en
di = lambda es, en: en if IDIOMA == 'en' else es
CHARS = ''.join(chr(c) for c in range(32, 127)) + 'áéíóúüñÁÉÍÓÚÜÑçÇãõÃÕâêôÂÊÔàÀ¿¡°ºª€–—“”‘’…·«»×'
CHARS += 'äëïöÄËÏÖèìòùÈÌÒÙ£¥©®™•½¼¾±÷²³'
PROPIOS = {   # signos que no traen las letras: trazos en milésimas del tamaño, (x, y) desde la línea de base
    '→': (900, [((80, 330), (800, 330)), ((560, 560), (810, 322)), ((560, 100), (810, 338))]), '←': (900, [((100, 330), (820, 330)), ((340, 560), (90, 322)), ((340, 100), (90, 338))]),
    '✓': (820, [((110, 330), (330, 95)), ((300, 95), (720, 640))]), '✗': (760, [((130, 90), (630, 600)), ((130, 600), (630, 90))])}

class Fuente:
    def __init__(s, nombre, ancho, alto, base, letras, colores, copyright):
        """ancho y alto en px (a 16 px de letra); base = línea de base desde arriba; letras = {clave: (archivo, peso o None)};
        colores = {nombre: (claro, oscuro)}"""
        s.nombre, s.W, s.H, s.BASE, s.copyright = nombre, ancho, alto, base, copyright
        s.UPM, s.U = 640, 40
        s.src = {}
        for k, (arch, peso) in letras.items():
            f = TTFont(os.path.join(AQUI, 'letras', arch))
            if peso: f = instancer.instantiateVariableFont(f, {'wght': peso}, inplace=False)
            s.src[k] = (f, f.getGlyphSet(), f.getBestCmap(), f['hmtx'], f['head'].unitsPerEm)
        s.chars = [c for c in CHARS if all(ord(c) in v[2] for v in s.src.values())] + list(PROPIOS)
        s.nm = {c: 'c%04X' % ord(c) for c in s.chars}
        s.T = list(s.nm.values())
        s.colores = {k: v for k, v in colores.items() if v}   # un color en None es el color del texto: lo elige quien usa la fuente
        s.col = {k: 0xFFFF for k in colores}; s.col.update({k: i for i, k in enumerate(s.colores)})
        s.glyphs, s.adv, s.layers = {}, {}, {}
        s.paso, s.ancla, s.bases, s.cuelgan = {}, {}, [], []
        s.ests, s.pre, s.main, s.inicio, s.post, s.feats = [], [], [], [], [], {'ccmp': ['main']}
        s.clases = []; s.n = 0; s.cache = {}
        k0 = next(iter(letras))
        for c in s.chars: s.letra(s.nm[c], c, 14, k0, base)
    # ----- dibujo (px, desde arriba a la izquierda del renglón) -----
    def u(s, px): return int(round(px * s.U))
    def P(s, x, y): return (int(round(x * s.U)), int(round((s.BASE - y) * s.U)))
    def put(s, name, draw, a=0):
        p = TTGlyphPen(None); draw(p); s.glyphs[name] = p.glyph(); s.adv[name] = a
    def poly(s, *pts): return lambda p: s._poly(p, pts)
    def _poly(s, p, pts):
        if sum(a[0]*b[1] - b[0]*a[1] for a, b in zip(pts, pts[1:]+pts[:1])) < 0: pts = pts[::-1]   # todos para el mismo lado: si no, donde se cruzan queda un hueco
        p.moveTo(s.P(*pts[0])); [p.lineTo(s.P(*q)) for q in pts[1:]]; p.closePath()
    def rect(s, x, y, w, h): return s.poly((x, y+h), (x, y), (x+w, y), (x+w, y+h))
    def rrect(s, x, y, w, h, r, esq='1111'):
        a, b, c, d = [r if e == '1' else 0 for e in esq]; P = s.P
        def f(p):
            p.moveTo(P(x, y+h-d)); p.lineTo(P(x, y+a))
            if a: p.qCurveTo(P(x, y), P(x+a, y))
            p.lineTo(P(x+w-b, y))
            if b: p.qCurveTo(P(x+w, y), P(x+w, y+b))
            p.lineTo(P(x+w, y+h-c))
            if c: p.qCurveTo(P(x+w, y+h), P(x+w-c, y+h))
            p.lineTo(P(x+d, y+h))
            if d: p.qCurveTo(P(x, y+h), P(x, y+h-d))
            p.closePath()
        return f
    def circ(s, cx, cy, r):
        an = lambda k, R: s.P(cx+R*math.cos(k*math.pi/4), cy+R*math.sin(k*math.pi/4))
        def f(p):
            p.moveTo(an(0, r))
            for i in range(8): p.qCurveTo(an(i+.5, r/math.cos(math.pi/8)), an(i+1, r))
            p.closePath()
        return f
    def linea(s, x0, y0, x1, y1, g):
        d = math.hypot(x1-x0, y1-y0); nx, ny = -(y1-y0)/d*g/2, (x1-x0)/d*g/2
        return s.poly((x0+nx, y0+ny), (x1+nx, y1+ny), (x1-nx, y1-ny), (x0-nx, y0-ny))
    def junto(s, *fs): return lambda p: [f(p) for f in fs]
    def palabra(s, texto, size, k, x, y):
        f, gs, cm, hm, upm = s.src[k]; e = size * s.U / upm
        def dib(p):
            X = x * s.U
            for c in texto:
                s._glifo(p, k, cm[ord(c)], e, X, y)
                X += hm[cm[ord(c)]][0] * e
        dib.ancho = sum(hm[cm[ord(c)]][0] for c in texto) * e / s.U
        return dib
    def _glifo(s, p, k, g, e, X, y):
        gs = s.src[k][1]; rec = DecomposingRecordingPen(gs); gs[g].draw(rec)
        rec.replay(TransformPen(p, (e, 0, 0, e, X, (s.BASE-y)*s.U)))
    def shape(s, draw):
        s.n += 1; n = 'z%d' % s.n; s.put(n, draw); return n
    def color(s, name, capas, a=0, dx=0, dy=0):
        """glifo pintado; capas = [(dibujo, color)] de atrás para adelante"""
        prim = next((d for d, _ in capas if not isinstance(d, str)), None)
        s.put(name, prim or (lambda p: None), a)   # el contorno propio le dice a Firefox hasta dónde llega el dibujo
        if capas: s.layers[name] = [(d if isinstance(d, str) else s.shape(d), s.col[c]) for d, c in capas]
        s.paso[name] = (dx, dy); return name
    def fondo(s, name, capas):
        s.color(name, capas, s.u(s.W)); del s.paso[name]; s.bases.append(name)
    def vacio(s, *names, dx=0, dy=0):
        for n in names: s.put(n, lambda p: None); s.paso[n] = (dx, dy)
    # ----- letras -----
    def letra(s, dest, c, size, k, y, pinta=None):
        f, gs, cm, hm, upm = s.src[k]; e = size * s.U / upm
        if c in PROPIOS: a, tr = PROPIOS[c]; q = size/1000; ancho = a*q; dib = s.junto(*[s.linea(x0*q, y-y0*q, x1*q, y-y1*q, size*.095) for (x0, y0), (x1, y1) in tr])
        else: ancho = hm[cm[ord(c)]][0]*e/s.U; dib = lambda p: s._glifo(p, k, cm[ord(c)], e, 0, y)
        if pinta:   # la capa va en un glifo aparte: Firefox pinta mal una letra que es capa de sí misma
            s.put(dest, lambda p: None); s.layers[dest] = [(s.shape(dib), s.col[pinta])]
        else: s.put(dest, dib)
        s.paso[dest] = (ancho, 0)
    def estado(s, est, size, k, pinta, y, fondo=None):
        """una versión de cada letra; fondo(ancho) = capas que van detrás"""
        s.ests.append(est)
        for c, g in s.nm.items():
            n = g + '.' + est; s.letra(n, c, size, k, y, pinta)
            if fondo:
                a = s.paso[n][0]; q = (round(a, 3), est)
                if q not in s.cache: s.cache[q] = [(s.shape(d), s.col[cc]) for d, cc in fondo(a)]
                s.layers[n] = s.cache[q] + s.layers[n]
    def boton(s, est, y, h, relleno=None, borde=None, lado=14, r=4):
        """puntas l.est y r.est, y el fondo para las letras de ese estado"""
        def punta(der):
            m = (lambda x: lado-x) if der else (lambda x: x); P = lambda x, t: s.P(m(x), t); z = lado
            def lleno(p):
                p.moveTo(P(z+(0 if der else .5), y)); p.lineTo(P(r, y)); p.qCurveTo(P(0, y), P(0, y+r)); p.lineTo(P(0, y+h-r)); p.qCurveTo(P(0, y+h), P(r, y+h)); p.lineTo(P(z+(0 if der else .5), y+h)); p.closePath()
            def ce(p):
                p.moveTo(P(z, y)); p.lineTo(P(r, y)); p.qCurveTo(P(0, y), P(0, y+r)); p.lineTo(P(0, y+h-r)); p.qCurveTo(P(0, y+h), P(r, y+h)); p.lineTo(P(z, y+h))
                p.lineTo(P(z, y+h-1)); p.lineTo(P(r, y+h-1)); p.qCurveTo(P(1, y+h-1), P(1, y+h-r)); p.lineTo(P(1, y+r)); p.qCurveTo(P(1, y+1), P(r, y+1)); p.lineTo(P(z, y+1)); p.closePath()
            return ([(lleno, relleno)] if relleno else []) + ([(ce, borde)] if borde else [])
        s.puntas = getattr(s, 'puntas', {}); s.puntas[est] = punta
        s.color('l.'+est, punta(False), dx=lado); s.color('r.'+est, punta(True), dx=lado)
        def f(a):
            c = [(s.rect(0, y+1, a+1.5, h-2), relleno), (s.rect(0, y, a+.25, h), relleno)] if relleno else []   # así no se ven las uniones
            return c + ([(s.junto(s.rect(0, y, a+.25, 1), s.rect(0, y+h-1, a+.25, 1)), borde)] if borde else [])
        return f
    # ----- reglas: ‹x› es la letra x; @est las letras de un estado, @est_0 su arranque, @est_x todo -----
    def t(s, r): return re.sub('‹(.)›', lambda m: s.nm[m[1]], r)
    def cadena(s, palabra, mayus=True):
        return ' '.join('[%s %s]' % (s.nm[c], s.nm[c.upper()]) if mayus and c.isalpha() else s.nm[c] for i, c in enumerate(palabra))
    def lugar(s, est, ini, reglas=(), extra=(), texto=True, saltea=True):
        """en qué estado queda la letra que sigue a cada cosa"""
        if saltea: s.vacio('skip.'+est)
        a = ' '.join(ini) + (' skip.'+est if saltea else '')
        s.clases.append('@%s_0=[%s];' % (est, a))
        s.clases.append('@%s_x=[%s %s %s];' % (est, a, '@'+est if texto else '', ' '.join(extra)))
        s.main += [s.t(r) for r in reglas]
        if saltea: s.main.append(s.t("sub @%s_0 ‹ ›' by skip.%s;" % (est, est)))
        if texto: s.main.append("sub @%s_x @T' by @%s;" % (est, est))
    def multi(s, n, g, seq): s.pre.append('lookup %s { sub %s by %s; } %s;' % (n, s.t(g), seq, n))
    def arranca(s, *reglas): s.inicio += [s.t(r) for r in reglas]
    def mira(s, nombre, reglas, filtro=None, feat='ccmp'):
        """una pasada aparte; con filtro, solo ve esos glifos"""
        s.post.append('lookup %s {%s\n  %s\n} %s;' % (nombre, ' lookupflag UseMarkFilteringSet [%s];' % filtro if filtro else '', '\n  '.join(s.t(r) for r in reglas), nombre))
        s.feats.setdefault(feat, []).append(nombre)
    def contar(s, nombre, primero, resto, mx, sufijo):
        """numera columnas o etapas: X.total.orden, sin mirar las letras del medio"""
        nom = {}; hechos = []
        for n in range(1, mx+1):
            for i in range(n):
                g = primero if i == 0 else resto; k = 's_%s_%d_%d' % (nombre, n, i); nom[n, i] = (k, g)
                s.post.append('lookup %s { sub %s by %s; } %s;' % (k, g, sufijo(g, n, i), k)); hechos.append(sufijo(g, n, i))
        vis = ' '.join(dict.fromkeys([primero, resto])); h = ' '.join(hechos)
        s.mira(nombre, ["ignore sub [%s %s] [%s]';" % (h, vis, vis)] + ['sub ' + ' '.join("%s' lookup %s" % (nom[n, i][1], nom[n, i][0]) for i in range(n)) + ';' for n in range(mx, 0, -1)], vis + ' ' + h)
    def cuelga(s, hijos, padres):
        """hijos que se ubican contra su columna y no contra la letra anterior"""
        s.cuelgan.append((hijos, padres))
    # ----- armado -----
    def armar(s, archivo):
        u, A = s.u, []
        est = lambda e: ' '.join(g + '.' + e for g in s.T)
        delest = {g + '.' + e for e in s.ests for g in s.T}
        trig = [n for n in s.adv if n not in s.nm.values() and n not in delest and n not in s.bases and not re.fullmatch(r'z\d+', n)]
        marcas = s.T + sorted(delest) + trig
        A += ['languagesystem DFLT dflt; languagesystem latn dflt;', '@T=[%s];' % ' '.join(s.T)] + ['@%s=[%s];' % (e, est(e)) for e in s.ests]
        A += s.clases + ['@BASE=[%s];' % ' '.join(s.bases), '@ALL=[@BASE @T %s %s];' % (' '.join(trig), ' '.join('@'+e for e in s.ests))]
        A += s.pre + ['lookup main {'] + ['  '+r for r in s.main] + ["  ignore sub @ALL @ALL';"] + ['  '+r for r in s.inicio] + ['} main;'] + s.post
        for f, ls in s.feats.items(): A.append('feature %s { %s } %s;' % (f, ' '.join('lookup %s;' % l for l in ls), f))
        for g, x in s.ancla.items(): A.append('markClass %s <anchor %d 0> @FONDO;' % (g, -u(x)))
        A.append('lookup pB { pos base @BASE <anchor 0 0> mark @FONDO; } pB;')
        colg = {h for hs, _ in s.cuelgan for h in hs}
        A.append('markClass [%s] <anchor 0 0> @CADENA;' % ' '.join(m for m in marcas if m not in s.ancla and m not in colg and m not in s.T))
        por = {}
        for m in marcas:
            if m not in s.T: por.setdefault((u(s.paso[m][0]), -u(s.paso[m][1])), []).append(m)
        A += ['lookup pC {'] + ['  pos mark [%s] <anchor %d %d> mark @CADENA;' % (' '.join(gs), x, y) for (x, y), gs in sorted(por.items())] + ['} pC;']
        kk = ['pC']
        for i, (hs, ps) in enumerate(s.cuelgan):
            A.append('markClass [%s] <anchor 0 0> @CUELGA%d;' % (' '.join(hs), i))
            A.append('lookup pD%d { lookupflag UseMarkFilteringSet [%s %s]; pos mark [%s] <anchor 0 0> mark @CUELGA%d; } pD%d;' % (i, ' '.join(ps), ' '.join(hs), ' '.join(ps), i, i)); kk.append('pD%d' % i)
        A.append('feature mark { lookup pB; } mark; feature mkmk { %s } mkmk;' % ' '.join('lookup %s;' % k for k in kk))
        A.append('table GDEF { GlyphClassDef @BASE, , [%s], ; } GDEF;' % ' '.join(marcas))
        fea = '\n'.join(A)
        # Con placa de video, Chrome y Edge pintan juntas primero las piezas de menos de 256 px y después las grandes: el fondo tapaba
        # las letras. Una capa transparente que llega lejos hace que todas cuenten como grandes, y así se pintan en orden.
        lejos = s.shape(s.junto(s.poly((-1, 1), (-1, 0), (0, 0)), s.poly((s.W-1, 1), (s.W-1, 0), (s.W, 0))))
        s.layers = {g: [(lejos, len(s.colores))] + c for g, c in s.layers.items()}
        s.put('.notdef', s.rect(1, 6, 8, 14), u(10))
        orden = ['.notdef'] + s.T + [n for n in s.glyphs if n != '.notdef' and n not in s.nm.values()]
        for i, (cola, mas) in enumerate((('', ''), ('-oscura', ' Oscura'))): s._guarda(archivo + cola, s.nombre + mas, i, orden, fea)
    def _guarda(s, archivo, nombre, tono, orden, fea):
        u = s.u
        fb = FontBuilder(s.UPM, isTTF=True); fb.setupGlyphOrder(orden)
        fb.setupCharacterMap({**{ord(c): g for c, g in s.nm.items()}, 0xA0: s.nm[' ']})
        fb.setupGlyf({n: s.glyphs[n] for n in orden}); gl = fb.font['glyf']
        fb.setupHorizontalMetrics({n: (s.adv[n], getattr(gl[n], 'xMin', 0) or 0) for n in orden})
        asc, desc = u(s.BASE), u(s.H - s.BASE)
        fb.setupHorizontalHeader(ascent=asc, descent=-desc, lineGap=0)
        fb.setupNameTable({'familyName': nombre, 'styleName': 'Regular', 'version': 'Version 0.2', 'copyright': s.copyright,
                           'licenseDescription': 'SIL Open Font License 1.1', 'licenseInfoURL': 'https://openfontlicense.org'})
        fb.setupOS2(version=4, sTypoAscender=asc, sTypoDescender=-desc, sTypoLineGap=0, usWinAscent=asc, usWinDescent=desc, fsSelection=0x40 | 0x80, achVendID='TEST')
        fb.setupPost(keepGlyphNames=False)
        rgb = lambda h: tuple(int(h[i:i+2], 16)/255 for i in (1, 3, 5)) + (1.0,)
        fb.setupCPAL([[rgb(v[tono]) for v in s.colores.values()] + [(0, 0, 0, 0)]])
        fb.setupCOLR(s.layers, version=0)
        addOpenTypeFeaturesFromString(fb.font, fea)
        d = os.path.join(AQUI, '..', 'fuentes', IDIOMA, archivo); os.makedirs(os.path.dirname(d), exist_ok=True); fb.font.save(d + '.ttf'); fb.font.flavor = 'woff2'; fb.font.save(d + '.woff2')
        print(nombre, 'glifos', len(orden), 'woff2', os.path.getsize(d + '.woff2'))
