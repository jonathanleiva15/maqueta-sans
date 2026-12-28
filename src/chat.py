# Maqueta Chat: un mensaje de Slack (Block Kit) a partir de texto.
from motor import Fuente, di
C = {'tinta': ('#1D1C1D', '#D1D2D3'), 'gris': ('#616061', '#ABABAD'), 'sup': ('#FFFFFF', '#1A1D21'), 'blanco': ('#FFFFFF', '#FFFFFF'), 'avatar': ('#4A154B', '#7C3085'),
     'verde': ('#007A5A', '#007A5A'), 'rojo': ('#E01E5A', '#E8527F'), 'azul': ('#1264A3', '#1D9BD1'), 'menfon': ('#E3F0F9', '#1B3A4F'), 'filo': ('#DDDDDD', '#3A3D42'), 'borde': ('#A9A9AA', '#75777B'),
     'codfon': ('#F2F2F3', '#2C2F34'), 'codigo': ('#C01343', '#E8912D'), 'pil': ('#EFEFEF', '#2C2F34'), 'app': ('#E4E4E4', '#3A3D42'),
     'ama': ('#F5B82E', '#F5B82E'), 'naranja': ('#E8730C', '#F08A2B'), 'cel': ('#5EB5E8', '#5EB5E8'), 'negro': ('#1D1C1D', '#1D1C1D'), 'ok': ('#2EB67D', '#2EB67D')}
f = Fuente('Maqueta Chat', 600, 26, 18, {'n': ('lato-400.woff2', None), 'b': ('lato-700.woff2', None), 'x': ('lato-900.woff2', None), 'i': ('lato-400i.woff2', None), 'm': ('plex-mono.woff2', None)}, C,
           'Copyright 2026 Jonathan Leiva. Letters from Lato, Copyright (c) 2010-2011 by tyPoland Lukasz Dziedzic with Reserved Font Name "Lato", and IBM Plex Mono, Copyright 2017 IBM Corp. with Reserved Font Name "Plex"')
W, H, X, J = f.W, f.H, 46, f.junto
f.estado('tx', 15, 'n', 'tinta', 18); f.estado('tb', 15, 'x', 'tinta', 18); f.estado('ti', 15, 'i', 'tinta', 18)
f.estado('tc', 13, 'm', 'codigo', 17.5, lambda a: [(f.rect(0, 3, a+.6, 20), 'codfon')])
f.estado('men', 15, 'n', 'azul', 18, lambda a: [(f.rect(0, 3, a+.6, 20), 'menfon')])
f.estado('nom', 15, 'x', 'tinta', 16); f.estado('hor', 12, 'n', 'gris', 16); f.estado('hd', 18, 'x', 'tinta', 19); f.estado('cx', 13, 'n', 'gris', 17.5)
f.estado('et', 15, 'b', 'tinta', 18); f.estado('re', 12, 'b', 'azul', 17)
f.estado('bn', 13, 'b', 'tinta', 17.5, f.boton('bn', -1, 28, borde='borde', lado=12, r=6))
f.estado('bv', 13, 'b', 'blanco', 17.5, f.boton('bv', -1, 28, relleno='verde', lado=12, r=6))
f.estado('br', 13, 'b', 'blanco', 17.5, f.boton('br', -1, 28, relleno='rojo', lado=12, r=6))
f.fondo('base.msg', [(f.rrect(0, 2, 36, 36, 8), 'avatar'), (J(f.rrect(8, 13, 20, 16, 4), f.rect(17, 8.5, 2, 5), f.circ(18, 8, 2)), 'blanco'), (J(f.circ(14, 20, 2.2), f.circ(22, 20, 2.2), f.rrect(14, 24.4, 8, 1.8, .9)), 'avatar')])
f.fondo('base.lin', []); f.fondo('base.div', [(f.rect(X, 12.5, W-X, 1), 'filo')]); f.fondo('base.cit', [(f.rrect(X, 0, 4, H+1, 0), 'filo')])
f.vacio('st.nom', 'st.tx', 'st.hd', 'st.cx', 'st.re', 'st.cit', 'pf', 'obs', 'cbs', 'ois', 'cis', 'dash', 'hor.sp', 'x.bv', 'x.br')
f.letra('colon.et', ':', 15, 'b', 18, 'tinta'); f.paso['colon.et'] = (7, 0)
for g, x in {'st.nom': X, 'st.tx': X, 'st.hd': X, 'st.cx': X, 'st.re': X, 'st.cit': X+14}.items(): f.ancla[g] = x
f.color('st.vin', [(f.circ(6, 13, 2.6), 'tinta')], dx=18); f.ancla['st.vin'] = X
f.color('app', [(f.rrect(8, 4.5, 30, 15, 3), 'app'), (f.palabra('APP', 10, 'b', 13.2, 15.6), 'gris')], dx=46)
f.color('oc', [(f.rrect(0, 3, 5, 20, 4, '1001'), 'codfon')], dx=4.5); f.color('cc', [(f.rrect(0, 3, 4.5, 20, 4, '0110'), 'codfon')], dx=4.5)
f.vacio('gap', dx=8)
for e in ('bn', 'bv', 'br'): f.color('l0.'+e, f.puntas[e](False), dx=12); f.ancla['l0.'+e] = X
# campos en 1 a 3 columnas
FM = 3
for n in range(1, FM+1):
    for i in range(n): g = 'pf.%d.%d' % (n, i); f.color(g, [] if i == 0 else [(f.rect(-8, 0, W-X-i*(W-X)/n+8, H), 'sup')]); f.ancla[g] = X+i*(W-X)/n
# emojis dibujados en 18x18
c_, r_, p_, l_ = f.circ, f.rrect, f.poly, f.linea
EMO = {'check': [(r_(0, 0, 18, 18, 4), 'ok'), (p_((3.6, 9.4), (5.4, 7.6), (7.8, 10), (12.9, 4.8), (14.7, 6.6), (7.8, 13.6)), 'blanco')],
 di('alerta', 'alert'): [(p_((9, 0.5), (18, 16.5), (0, 16.5)), 'ama'), (J(r_(8, 5.5, 2, 6, 1), c_(9, 13.9, 1.2)), 'negro')],
 di('fuego', 'fire'): [(p_((9.5, 0), (13.5, 5), (14.6, 8), (16, 6.6), (16.6, 11), (14.6, 15.6), (9, 18), (3.4, 15.6), (1.6, 11), (3.4, 6.4), (6.4, 8), (7.2, 3.6)), 'naranja'), (p_((9.3, 8), (12.4, 12), (12, 15.6), (9, 17.4), (6, 15.6), (5.8, 12.4)), 'ama')],
 di('ojos', 'eyes'): [(J(r_(0, 2, 8.4, 14, 4.2), r_(9.6, 2, 8.4, 14, 4.2)), 'gris'), (J(r_(.8, 2.8, 6.8, 12.4, 3.4), r_(10.4, 2.8, 6.8, 12.4, 3.4)), 'blanco'), (J(c_(3.2, 10, 2.1), c_(12.8, 10, 2.1)), 'negro')],
 di('reloj', 'clock'): [(c_(9, 9, 9), 'gris'), (c_(9, 9, 7.4), 'blanco'), (J(l_(9, 9.4, 9, 4, 1.5), l_(8.6, 9, 13, 9, 1.5)), 'negro')],
 di('corazon', 'heart'): [(J(c_(5.2, 6, 4.6), c_(12.8, 6, 4.6), p_((1.2, 8.4), (9, 5), (16.8, 8.4), (9, 17))), 'rojo')],
 di('fiesta', 'party'): [(p_((1, 17), (5.6, 5.4), (12.6, 12.4)), 'ama'), (J(c_(12, 3.4, 1.5), c_(16.2, 8, 1.3)), 'rojo'), (J(c_(8.4, 2, 1.1), c_(16, 13.6, 1.4)), 'cel'), (J(c_(15.4, 2.6, 1.2), l_(9.6, 7.6, 13, 6.4, 1.3)), 'ok')]}
def mover(cap, esc, dx, dy):
    from fontTools.pens.transformPen import TransformPen
    return [(lambda p, d=d: d(TransformPen(p, (esc, 0, 0, esc, f.u(dx), f.u(f.BASE)*(1-esc)-f.u(dy)))), c) for d, c in cap]
LUG = {'tx': (1, 0, 4, 22), 'hd': (1.05, 0, 3.5, 25), 'cx': (.85, 0, 5, 19.5), 're': (.8, 8, 6, 28)}   # escala, x, y, ancho
for e, cap in EMO.items():
    for l, (esc, dx, dy, av) in LUG.items():
        f.color('em.%s.%s' % (e, l), ([(r_(0, 1.5, 43, 23, 11.5), 'pil')] if l == 're' else []) + mover(cap, esc, dx, dy), dx=av)
    for k in (2, 3): f.color('em.%s.re.%d' % (e, k), [(r_(0, 1.5, 36+7*k, 23, 11.5), 'pil')] + mover(cap, *LUG['re'][:3]), dx=28)
f.vacio(*['ef.'+l for l in LUG], *['es.'+l for l in LUG])

EMS = {l: ' '.join('em.%s.%s' % (e, l) for e in EMO) for l in LUG}
def emojis(l):
    r = ["sub [%s es.%s] ‹:›' by ef.%s;" % (EMS[l], l, l), "sub [%s es.%s] @T' by es.%s;" % (EMS[l], l, l)]
    r += ["sub @%s_x ‹:›' %s ‹:› by em.%s.%s;" % (l, f.cadena(e, False), e, l) for e in EMO]
    return r + di(["sub @%s_x ‹:›' %s ‹:› by em.corazon.%s;" % (l, f.cadena('corazón', False), l)], [])
f.main += [f.t(x) for l in LUG for x in emojis(l)[:2]]
f.lugar('nom', ['st.nom'], ["sub @nom_x ‹ ›' ‹|› by hor.sp;", "sub [@nom hor.sp] ‹|›' by app;"])
f.lugar('hor', ['app']); f.lugar('hd', ['st.hd', 'ef.hd'], emojis('hd')[2:]); f.lugar('cx', ['st.cx', 'ef.cx'], emojis('cx')[2:])
f.lugar('re', ['st.re', 'ef.re'], emojis('re')[2:] + ["sub @re ‹ ›' ‹:› by gap.re;"], ['gap.re']); f.vacio('gap.re', dx=14)
INI = "[st.tx st.cit st.vin skip.tx colon.et %s ‹(›.tx]" % ('‹ ›.tx')
f.lugar('et', ['pf'], ["sub @et_x ‹:›' by colon.et;", "sub @et_x ‹|›' by pf;"])
f.lugar('tx', ['st.tx', 'st.cit', 'st.vin', 'colon.et', 'ef.tx'], [
    "sub %s ‹*›' @noesp by obs;" % INI, "sub %s ‹_›' @noesp by ois;" % INI, "sub @tx_x ‹" + chr(96) + "›' by oc;", "sub %s [‹@› ‹#›]' @noesp by [‹@›.men ‹#›.men];" % INI,
    "sub [colon.et @tx skip.tx] ‹|›' by pf.t;"] + emojis('tx')[2:], ['cbs', 'cis', 'cc'])
f.vacio('pf.t')
f.lugar('tb', ['obs'], ["sub @tb ‹*›' by cbs;"], saltea=False); f.lugar('ti', ['ois'], ["sub @ti ‹_›' by cis;"], saltea=False); f.lugar('tc', ['oc'], ["sub @tc_x ‹" + chr(96) + "›' by cc;"], saltea=False)
PUN = '‹ › ‹.› ‹,› ‹;› ‹:› ‹!› ‹?› ‹)›'
f.clases.append(f.t('@finmen=[%s]; @finmentx=[%s];' % (PUN, ' '.join('‹%s›.tx' % c for c in ' .,;:!?)'))))
f.main += ["sub @men @finmen' by @finmentx;", "sub @men @T' by @men;"]
for e in ('bn', 'bv', 'br'): f.lugar(e, ['l0.'+e, 'l.'+e] + ([] if e == 'bn' else ['x.'+e]), ["sub [l0.%s l.%s] [‹*› ‹!›]' by x.%s;" % (e, e, e)] * (e != 'bn') + ["sub @%s_x ‹]›' by r.%s;" % (e, e)], saltea=False)
f.lugar('aft', ['r.bn', 'r.bv', 'r.br', 'gap'], ["sub @aft_0 ‹[›' ‹*› by l.bv;", "sub @aft_0 ‹[›' ‹!› by l.br;", "sub @aft_0 ‹[›' by l.bn;", "sub @aft_0 @T' by gap;"], texto=False, saltea=False)
f.main += [f.t("sub [base.div dash] ‹-›' by dash;")]
f.multi('mMsg', '‹@›', 'base.msg st.nom'); f.multi('mArr', '‹@›', 'base.lin st.tx %s.men' % f.nm['@']); f.multi('mAst', '‹*›', 'base.lin st.vin'); f.multi('mHd', '‹#›', 'base.lin st.hd'); f.multi('mCit', '‹>›', 'base.cit st.cit'); f.multi('mDiv', '‹-›', 'base.div dash'); f.multi('mVin', '‹-›', 'base.lin st.vin')
f.multi('mFil', '‹|›', 'base.lin pf'); f.multi('mCx', '‹~›', 'base.lin st.cx'); f.multi('mRe', '‹+›', 'base.lin st.re')
for e in ('bn', 'bv', 'br'): f.multi('mB'+e, '‹[›', 'base.lin l0.'+e)
f.multi('mObs', '‹*›', 'base.lin st.tx obs'); f.multi('mOis', '‹_›', 'base.lin st.tx ois'); f.multi('mCod', '‹' + chr(96) + '›', 'base.lin st.tx oc'); f.multi('mMen', '‹#›', 'base.lin st.tx %s.men' % f.nm['#'])
for e in EMO: f.multi('mE'+e, '‹:›', 'base.lin st.tx em.%s.tx' % e)
f.pre.append('lookup mTx {\n' + '\n'.join('  sub %s by base.lin st.tx %s;' % (g, 'skip.tx' if c == ' ' else g+'.tx') for c, g in f.nm.items()) + '\n} mTx;')
# quien manda lleva la hora después de una barra; sin barra, la arroba es una mención
f.arranca(*["sub ‹@›' lookup mMsg %s ‹|›;" % ' '.join(['@T']*k) for k in range(1, 41)], "sub ‹@›' lookup mArr @noesp;", "sub ‹*›' lookup mAst ‹ ›;", "sub ‹#›' lookup mHd ‹ ›;", "sub ‹>›' lookup mCit;", "sub ‹-›' lookup mDiv ‹-› ‹-›;", "sub ‹-›' lookup mVin ‹ ›;", "sub ‹|›' lookup mFil;", "sub ‹~›' lookup mCx;", "sub ‹+›' lookup mRe ‹ ›;",
          "sub ‹[›' lookup mBbv ‹*›;", "sub ‹[›' lookup mBbr ‹!›;", "sub ‹[›' lookup mBbn;", "sub ‹*›' lookup mObs;", "sub ‹_›' lookup mOis;", "sub ‹" + chr(96) + "›' lookup mCod;", "sub ‹#›' lookup mMen;",
          *["sub ‹:›' lookup mE%s %s ‹:›;" % (e, f.cadena(e, False)) for e in EMO], "sub @T' lookup mTx;")
f.clases = [c.replace('@et_x=[', '@et_x=[pf.t ').replace('@et_0=[', '@et_0=[pf.t ') if c.startswith('@et_') else c for c in f.clases]
f.clases.append('@noesp=[%s];' % ' '.join(g for c, g in f.nm.items() if c != ' '))
for k in (3, 2): f.mira('pil%d' % k, ["sub em.%s.re' %s by em.%s.re.%d;" % (e, ' '.join(['@re']*k), e, k) for e in EMO], EMS['re'] + ' @re')
f.mira('uno', ["sub pf.t' by pf;"])
f.contar('cF', 'pf', 'pf', FM, lambda g, n, i: 'pf.%d.%d' % (n, i))
f.armar('MaquetaChat')
