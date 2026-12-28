# Maqueta Pantalla: una pantalla de registro de Salesforce a partir de texto. ss01 = modo edición. El color de la marca es el color del texto.
from motor import Fuente, di
C = {'sup': ('#FFFFFF', '#1B1B1D'), 'blanco': ('#FFFFFF', '#FFFFFF'), 'tinta': ('#181818', '#EDEDED'), 'gris': ('#5C5C5C', '#ADADAD'), 'marca': None,
     'enmarca': ('#FFFFFF', '#FFFFFF'), 'borde': ('#C9C9C9', '#55555A'), 'banda': ('#F3F3F3', '#2A2A2D'), 'hecha': ('#2E844A', '#2E844A'), 'actual': None,
     'etapa': ('#EAEAEA', '#38383C'), 'rojo': ('#BA0517', '#FF8A8A'), 'medio': ('#747474', '#9A9AA0'), 'filo': ('#E5E5E5', '#333337'),
     'cuenta': ('#5867E8', '#5867E8'), 'oport': ('#DD5A1B', '#DD5A1B'), 'contacto': ('#9050E9', '#9050E9'), 'caso': ('#E3066A', '#E3066A')}
f = Fuente('Maqueta Pantalla', 720, 48, 34, {'n': ('inter.woff2', 400), 'b': ('inter.woff2', 600)}, C,
           'Copyright 2026 Jonathan Leiva. Letters from Inter, Copyright 2016 The Inter Project Authors (https://github.com/rsms/inter)')
W, H, PAD, GAP = f.W, f.H, 20, 24

# ---------- letras por lugar ----------
f.estado('lab', 12, 'n', 'gris', 17); f.estado('val', 14, 'n', 'tinta', 36); f.estado('lnk', 14, 'n', 'marca', 36); f.estado('pic', 14, 'n', 'tinta', 36)
f.estado('obj', 12, 'n', 'gris', 19); f.estado('nam', 18, 'b', 'tinta', 38); f.estado('sec', 14, 'b', 'tinta', 29)
f.estado('pth', 13, 'n', 'tinta', 28.5); f.estado('ptw', 13, 'b', 'blanco', 28.5)
f.estado('th', 12, 'b', 'gris', 28.5); f.estado('td', 13, 'n', 'tinta', 28.5)
f.estado('bn', 13, 'n', 'marca', 28.5, f.boton('bn', 8, 32, borde='medio')); f.estado('bb', 13, 'n', 'enmarca', 28.5, f.boton('bb', 8, 32, relleno='marca'))
f.estado('tab', 14, 'n', 'gris', 29); f.estado('tba', 14, 'b', 'tinta', 29, lambda a: [(f.rect(0, 45, a+.4, 3), 'marca')])

# ---------- fondos de renglón ----------
liso = f.shape(f.rect(0, 0, W, H+1)); ancho = W-2*PAD+16
f.fondo('base.row', [(liso, 'sup')])
f.fondo('base.sec', [(liso, 'sup'), (f.rrect(PAD-8, 9, ancho, 31, 4), 'banda'), (f.poly((PAD+1, 21.5), (PAD+11, 21.5), (PAD+6, 27.5)), 'gris')])
f.fondo('base.th', [(liso, 'sup'), (f.rect(PAD-8, 8, ancho, 40), 'banda'), (f.rect(PAD-8, 47, ancho, 1), 'borde')])
f.fondo('base.tr', [(liso, 'sup'), (f.rect(PAD-8, 47, ancho, 1), 'filo')])
f.fondo('base.tab', [(liso, 'sup'), (f.rect(PAD-8, 47, ancho, 1), 'borde')])
J = f.junto
OBJ = {  # palabra con la que empieza -> color, dibujo, detalle
 'acc': (di('Cuenta', 'Account'), 'cuenta', J(f.rect(27, 16, 11, 20), f.rect(40, 22, 7, 14)), J(*[f.rect(x, t, 2, 2.2) for x in (29.5, 33.5) for t in (19, 23.5, 28)], f.rect(42.4, 25, 2.2, 2.2), f.rect(42.4, 29.5, 2.2, 2.2))),
 'opp': (di('Oportunidad', 'Opportunity'), 'oport', J(f.poly((28, 31), (27, 19.5), (32, 24), (37, 17), (42, 24), (47, 19.5), (46, 31)), f.rect(28, 33, 18, 2.6)), None),
 'con': (di('Contacto', 'Contact'), 'contacto', J(f.circ(37, 21.5, 5), f.rrect(27.5, 28.5, 19, 8, 6, '1100')), None),
 'cas': (di('Caso', 'Case'), 'caso', J(f.rrect(27, 21, 20, 14, 2), f.rrect(32, 17, 10, 3, 1.5, '1100')), f.rect(27, 27, 20, 1.4)),
 'gen': (None, 'medio', f.rrect(29, 16, 16, 20, 2), J(*[f.rect(32, t, 10, 1.6) for t in (21, 25, 29)]))}
for k, (_, c, dib, det) in OBJ.items():
    f.fondo('base.h.'+k, [(f.rrect(0, 0, W, H+1, 8, '1100'), 'sup'), (f.rrect(PAD, 9, 34, 34, 5), c), (dib, 'blanco')] + ([(det, c)] if det else []))

# ---------- marcadores ----------
f.vacio('start.f', 'pipe.f', 'colon.f', 'colon.h', 'start.h', 'start.s', 'at.k', 'lt.p', 'gt.x', 'gt.p', 'star.cur', 'star.w', 'bar.th', 'bar.td', 'bar.fin', 'skip.ptw', 'skip.cb', 'skip.cb2', 'l.h', 'til', 'til.a')
f.vacio('gap', dx=8); f.vacio('til.n', dx=28); f.vacio('start.t'); f.ancla['start.t'] = PAD
f.ancla['start.h'] = PAD+44; f.ancla['start.s'] = PAD+20
f.letra('star.req', '*', 13, 'b', 18.5, 'rojo')

# campos: 1 a 4 columnas. .e = caja de edición, .r = obligatorio vacío, .c = casilla
FMAX = 4; COL = []
lapiz = lambda x: J(*[f.poly(*[(x+a, 27+b) for a, b in q]) for q in ([(0, 9), (0, 7), (6, 1), (8, 3), (2, 9)], [(6.8, .2), (7.6, -.6), (9.6, 1.4), (8.8, 2.2)])])
aviso = f.shape(f.palabra(di('Completá este campo', 'Complete this field'), 13, 'n', 10, 38))
for n in range(1, FMAX+1):
    cw = (W-2*PAD-(n-1)*GAP)/n
    for i in range(n):
        g = ('start.f' if i == 0 else 'pipe.f') + '.%d.%d' % (n, i); COL.append(g); x = PAD+i*(cw+GAP)
        tapa = [] if i == 0 else [(f.rect(-GAP-16, 0, W-x+GAP+16, H), 'sup'), (f.rect(-GAP-17, 46, 17, 1), 'borde'), (lapiz(-GAP-12), 'medio')]
        tape = [] if i == 0 else [(f.rect(-GAP+.5, 0, W-x+GAP-.5, H), 'sup')]
        f.color(g, tapa + [(f.rect(0, 46, cw, 1), 'borde'), (lapiz(cw-12), 'medio')])
        f.color(g+'.e', tape + [(f.rrect(0, 21, cw, 26, 4), 'medio'), (f.rrect(1, 22, cw-2, 24, 3), 'sup')])
        f.color(g+'.r', tape + [(f.rrect(0, 21, cw, 26, 4), 'rojo'), (f.rrect(1.5, 22.5, cw-3, 23, 3), 'sup'), (aviso, 'rojo')])
        f.color(g+'.c', tape)
        for s in ('', '.e', '.r', '.c'): f.ancla[g+s] = x
    f.color('lt.e.%d' % n, [(f.poly((cw-32, 29.5), (cw-22, 29.5), (cw-27, 35)), 'gris')])
    f.color('at.e.%d' % n, [(f.circ(cw-28, 31, 4.6), 'gris'), (f.circ(cw-28, 31, 3.1), 'sup'), (f.linea(cw-25, 34, cw-21.5, 37.5, 1.7), 'gris')])
f.vacio('colon.e', dx=10, dy=2)
caja, hueco = f.rrect(0, 23.5, 16, 16, 2), f.rrect(1, 24.5, 14, 14, 1.5)
f.color('cb.on', [(caja, 'marca'), (f.poly((3, 31.6), (4.5, 30.1), (6.9, 32.5), (11.6, 27.6), (13.1, 29.1), (6.9, 35.5)), 'enmarca')], dx=20)
f.color('cb.off', [(caja, 'medio'), (hueco, 'sup')], dx=20)

# etapas: hasta 8. n = pendiente, d = hecha, c = actual
PMAX = 8; GT = []
for n in range(1, PMAX+1):
    cw = (W-2*PAD+8)/n
    for i in range(n):
        w, pt = cw-4, 11
        izq = [(0, 40), (0, 8)] if i == 0 else [(0, 40), (pt, 24), (0, 8)]
        s = f.shape(f.poly(*izq, *([(w, 8), (w, 40)] if i == n-1 else [(w, 8), (w+pt, 24), (w, 40)])))
        for e, c in (('n', 'etapa'), ('d', 'hecha'), ('c', 'actual')):
            g = 'gt.%d.%d.%s' % (n, i, e); f.color(g, [(s, c)], dx=12 if i == 0 else 20); f.ancla[g] = PAD-4+i*cw
        GT.append('gt.%d.%d' % (n, i))
# tablas: hasta 6 columnas
TMAX = 6
for n in range(1, TMAX+1):
    cw = (W-2*PAD)/n
    for i in range(n):
        for k, c in (('th', 'banda'), ('td', 'sup')):
            g = 'bar.%s.%d.%d' % (k, n, i); f.color(g, [] if i == 0 else [(f.rect(-10, 8, W-PAD+18-(PAD+i*cw), 39), c)]); f.ancla[g] = PAD+i*cw
# botones: los del pie desde la izquierda; los del encabezado contra la derecha, contando letras
f.color('l.b0', f.puntas['bb'](False), dx=14); f.ancla['l.b0'] = PAD
HMAX, LMAX = 3, 40
for n in range(1, HMAX+1):
    f.vacio('l.h.%d' % n, dx=14)
    for k in range(1, LMAX+1):
        g = 'l.h.%d.%d' % (n, k); f.color(g, f.puntas['bn'](False), dx=14); f.ancla[g] = W-PAD-28*n-8*(n-1)-7.05*k

# ---------- reglas ----------
P = "sub @%s_x ‹|›' by pipe.f;"
f.lugar('lab', ['start.f', 'pipe.f'], ["sub @lab_x ‹:›' by colon.f;", "sub @lab_x ‹*›' by star.req;", P % 'lab'], ['star.req'])
f.lugar('val', ['colon.f'], [P % 'val', "sub @val_0 ‹@›' by at.k;", "sub @val_0 ‹<›' by lt.p;", "sub @val_0 ‹[›' [‹x› ‹X›] ‹]› by cb.on;", "sub @val_0 ‹[›' ‹ › ‹]› by cb.off;"], ['skip.cb2'])
f.lugar('lnk', ['at.k'], [P % 'lnk']); f.lugar('pic', ['lt.p'], ["sub @pic_x ‹>›' by gt.x;", P % 'pic'], ['gt.x'])
f.lugar('cbx', ['cb.on', 'cb.off'], ["sub [cb.on cb.off] [‹x› ‹X› ‹ ›]' by skip.cb;", "sub skip.cb ‹]›' by skip.cb2;"], texto=False, saltea=False)
f.lugar('obj', ['start.h'], ["sub @obj_x ‹:›' by colon.h;", "sub @obj_x ‹[›' by l.h;"]); f.lugar('nam', ['colon.h'], ["sub @nam_x ‹[›' by l.h;"])
f.lugar('sec', ['start.s'], ["sub start.s ‹#›' by skip.sec;"])
f.lugar('pth', ['gt.p'], ["sub @pth_0 ‹*›' by star.cur;", "sub @pth_x ‹>›' by gt.p;"], ['star.cur'])
f.main.insert(0, f.t("sub star.cur ‹ ›' by skip.pth;"))
f.lugar('th', ['bar.th'], ["sub base.th bar.th ‹|›' by skip.th;", "sub @th_x ‹|›' by bar.th;"]); f.lugar('td', ['bar.td'], ["sub @td_x ‹|›' by bar.td;"])
f.lugar('bn', ['l.h', 'l.bn'], ["sub @bn_x ‹]›' by r.bn;"], saltea=False); f.lugar('bb', ['l.b0'], ["sub @bb_x ‹]›' by r.bb;"], saltea=False)
f.lugar('aft', ['r.bn', 'r.bb', 'gap'], ["sub @aft_0 ‹[›' by l.bn;", "sub @aft_0 @T' by gap;"], texto=False, saltea=False)
f.lugar('tab', ['start.t', 'til'], ["sub @tab_0 ‹*›' by til.a;", "sub @tab_x ‹ ›' ‹~› by skip.tab;", "sub @tab_x ‹~›' by til;"])
f.lugar('tba', ['til.a'], ["sub @tba_x ‹ ›' ‹~› by skip.tba;", "sub @tba_x ‹~›' by til;"])
f.multi('mSec', '‹#›', 'base.sec start.s'); f.multi('mPath', '‹>›', 'base.row gt.p'); f.multi('mTh', '‹|›', 'base.th bar.th'); f.multi('mTr', '‹|›', 'base.tr bar.td')
f.multi('mBtn', '‹[›', 'base.row l.b0'); f.multi('mTab', '‹~›', 'base.tab start.t')
for k in OBJ: f.multi('mH'+k, '‹#›', 'base.h.%s start.h' % k)
f.pre.append('lookup mField {\n' + '\n'.join('  sub %s by base.row start.f %s;' % (g, {' ': 'skip.lab', '*': 'star.req', ':': 'colon.f'}.get(c, g+'.lab')) for c, g in f.nm.items()) + '\n} mField;')
f.arranca("sub ‹#›' lookup mSec ‹#›;", *["sub ‹#›' lookup mH%s ‹ › %s;" % (k, f.cadena(o[0])) for k, o in OBJ.items() if o[0]], "sub ‹#›' lookup mHgen;", "sub ‹>›' lookup mPath;",
          "sub ‹|›' lookup mTh ‹|›;", "sub ‹|›' lookup mTr;", "sub ‹[›' lookup mBtn;", "sub ‹~›' lookup mTab;", "sub @T' lookup mField;")
f.mira('fin', ["ignore sub [bar.th bar.td]' %s [@th @td bar.th bar.td];" % ' '.join(['[skip.th skip.td]']*k) for k in range(4)] + ["sub [bar.th bar.td]' by bar.fin;"])
f.contar('cF', 'start.f', 'pipe.f', FMAX, lambda g, n, i: '%s.%d.%d' % (g, n, i))
f.contar('cP', 'gt.p', 'gt.p', PMAX, lambda g, n, i: 'gt.%d.%d.n' % (n, i))
f.contar('cTh', 'bar.th', 'bar.th', TMAX, lambda g, n, i: 'bar.th.%d.%d' % (n, i)); f.contar('cTd', 'bar.td', 'bar.td', TMAX, lambda g, n, i: 'bar.td.%d.%d' % (n, i))
f.mira('cH', ["sub l.h' %s by l.h.%d;" % (' '.join(['l.bn']*(n-1)), n) for n in range(HMAX, 0, -1)], 'l.h l.bn')
f.mira('cL', ["sub l.h.%d' %s by l.h.%d.%d;" % (n, ' '.join(['@bn']*k), n, k) for n in range(1, HMAX+1) for k in range(LMAX, 0, -1)], '@bn l.h.1 l.h.2 l.h.3')
for e in 'ndc': f.clases.append('@G%s=[%s];' % (e, ' '.join(g+'.'+e for g in GT)))
f.mira('eP', ["sub @Gn' star.cur by @Gc;"] + ["sub @Gn' %s star.cur by @Gd;" % ' '.join(['@Gn']*k) for k in range(1, PMAX)], '@Gn star.cur')
f.mira('wP', ["sub [@Gd @Gc skip.ptw star.w] [skip.pth star.cur]' by [skip.ptw star.w];", "sub [@Gd @Gc skip.ptw star.w @ptw] @pth' by @ptw;"])
f.mira('wT', ["sub [@tba @tab] til' by til.n;"], '@tba @tab til til.n')
# modo edición
for e in ('', '.e', '.r', '.c'): f.clases.append('@F%s=[%s];' % (e[1:], ' '.join(g+e for g in COL)))
f.mira('eC', ["sub @F' [cb.on cb.off] by @Fc;"], '@F cb.on cb.off', 'ss01')
f.clases.append('@lleno=[%s];' % ' '.join(g+'.'+e for e in ('val', 'lnk', 'pic') for c, g in f.nm.items() if c != ' '))
f.mira('eR', ["ignore sub @F' star.req colon.f @lleno;", "sub @F' star.req by @Fr;"], '@F @Fc star.req colon.f @lleno', 'ss01')
f.mira('eE', ["sub @F' by @Fe;"], None, 'ss01')
f.mira('eD', ["ignore sub colon.f' [cb.on cb.off];", "sub colon.f' by colon.e;"], 'colon.f cb.on cb.off @val @lnk @pic', 'ss01')
f.mira('eI', [r % (' '.join(g+'.e' for g in COL if '.f.%d.' % n in g), n) for n in range(1, FMAX+1) for r in ("sub [%s] lt.p' by lt.e.%d;", "sub [%s] at.k' by at.e.%d;")], '@F @Fe @Fr @Fc lt.p at.k', 'ss01')
f.cuelga(['colon.f', 'colon.e'], [g+e for g in COL for e in ('', '.e', '.r', '.c')]); f.cuelga(['colon.h'], ['start.h'])
f.armar('MaquetaPantalla')
