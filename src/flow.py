# Maqueta Flow: un flow de Salesforce, al estilo de Flow Builder, a partir de texto. Sin tope de pasos: cada renglón es uno.
from motor import Fuente, di
C = {'sup': ('#F3F3F3', '#1B1B1D'), 'blanco': ('#FFFFFF', '#FFFFFF'), 'tinta': ('#181818', '#EDEDED'), 'gris': ('#5C5C5C', '#ADADAD'), 'linea': ('#919191', '#77777C'),
     'verde': ('#2E844A', '#2E844A'), 'rojo': ('#BA0517', '#D03A47'), 'logica': ('#DD5A1B', '#DD5A1B'), 'datos': ('#C2286D', '#D0417F'), 'inter': ('#0B5CAB', '#2A78C8'), 'accion': ('#032D60', '#3C5A85'), 'chip': ('#FFFFFF', '#38383C')}
f = Fuente('Maqueta Flow', 720, 64, 36, {'n': ('inter.woff2', 400), 'b': ('inter.woff2', 600)}, C, 'Copyright 2026 Jonathan Leiva. Letters from Inter, Copyright 2016 The Inter Project Authors (https://github.com/rsms/inter)')
W, H, J = f.W, f.H, f.junto
f.estado('nom', 14, 'b', 'tinta', 31); f.estado('sal', 13, 'b', 'gris', 44)
f.fondo('base.flu', [(f.rect(0, 0, W, H+1), 'sup')])
CX = {1: [300], 2: [120, 420], 3: [56, 300, 540], 4: [34, 212, 390, 568]}; X1 = 300; G = 1.5; NM = 4
v = lambda x, a, b: f.rect(x-G/2, a, G, b-a); h = lambda a, b, y: f.rect(min(a, b)-G/2, y-G/2, abs(a-b)+G, G)

# íconos de 36x36 centrados en x=0, y=32
ci, rr, po, li, re_ = f.circ, f.rrect, f.poly, f.linea, f.rect
lupa = [(ci(-2, 30, 7), 'blanco'), (ci(-2, 30, 4.6), None), (li(3, 35, 8.5, 40.5, 3), 'blanco')]
K = {  # palabras que lo llaman, nombre en Flow Builder, color, forma, dibujo
 'inicio': (*di((['inicio'], 'Inicio'), (['start'], 'Start')), 'verde', 'o', [(po((-5, 24), (9, 32), (-5, 40)), 'blanco')]),
 'pantalla': (*di((['pantalla'], 'Pantalla'), (['screen'], 'Screen')), 'inter', 'c', [(rr(-10, 23, 20, 15, 2), 'blanco'), (re_(-8, 27.5, 16, 8.5), None), (J(re_(-5.5, 30, 8, 1.6), re_(-5.5, 33, 5, 1.6)), 'blanco')]),
 'buscar': (*di((['buscar', 'traer'], 'Obtener registros'), (['get', 'find'], 'Get Records')), 'datos', 'c', lupa),
 'crear': (*di((['crear'], 'Crear registros'), (['create'], 'Create Records')), 'datos', 'c', [(J(re_(-1.5, 23, 3, 18), re_(-9, 30.5, 18, 3)), 'blanco')]),
 'actualizar': (*di((['actualizar'], 'Actualizar registros'), (['update'], 'Update Records')), 'datos', 'c', [(J(po((-9, 41), (-9, 36.5), (3.5, 24), (8, 28.5), (-4.5, 41)), po((4.7, 22.8), (6.2, 21.3), (10.7, 25.8), (9.2, 27.3))), 'blanco')]),
 'borrar': (*di((['borrar', 'eliminar'], 'Eliminar registros'), (['delete'], 'Delete Records')), 'datos', 'c', [(J(re_(-9, 25, 18, 2.4), re_(-3.5, 22, 7, 3), po((-7.5, 28.6), (7.5, 28.6), (6, 42), (-6, 42))), 'blanco'), (J(re_(-3, 31, 1.6, 8), re_(1.4, 31, 1.6, 8)), None)]),
 'decision': (*di((['decisión', 'decision'], 'Decisión'), (['decision'], 'Decision')), 'logica', 'r', [(J(re_(-1.4, 32, 2.8, 10), li(0, 33, -7, 26, 2.8), li(0, 33, 7, 26, 2.8), po((-10, 22.5), (-3.5, 23.5), (-9, 29)), po((10, 22.5), (3.5, 23.5), (9, 29))), 'blanco')]),
 'asignar': (*di((['asignar'], 'Asignación'), (['assign'], 'Assignment')), 'logica', 'c', [(J(re_(-8, 26.5, 16, 3.2), re_(-8, 34, 16, 3.2)), 'blanco')]),
 'bucle': (*di((['bucle', 'repetir'], 'Bucle'), (['loop'], 'Loop')), 'logica', 'c', [(ci(0, 32, 9), 'blanco'), (ci(0, 32, 6.4), None), (re_(2, 21, 9, 8), None), (po((2, 19.6), (9.6, 25), (2, 29.6)), 'blanco')]),
 'accion': (*di((['acción', 'accion'], 'Acción'), (['action'], 'Action')), 'accion', 'c', [(po((3, 20.5), (-8, 34), (-1, 34), (-3, 43.5), (8, 29.5), (1, 29.5)), 'blanco')]),
 'correo': (*di((['correo', 'mail'], 'Enviar correo'), (['email'], 'Send Email')), 'accion', 'c', [(rr(-10.5, 24, 21, 16, 2), 'blanco'), (J(li(-9.5, 25.5, 0, 33.5, 1.7), li(0, 33.5, 9.5, 25.5, 1.7)), None)]),
 'esperar': (*di((['esperar', 'pausa'], 'Esperar'), (['wait'], 'Wait')), 'logica', 'c', [(ci(0, 32, 10), 'blanco'), (J(li(0, 33, 0, 25.5, 2), li(-.8, 32, 6, 32, 2)), None)]),
 'subflow': (['subflow', 'subflujo'], 'Subflow', 'accion', 'c', [(J(rr(-9, 22, 11, 8, 1.5), rr(-2, 34, 11, 8, 1.5), re_(-4.7, 30, 2, 9), re_(-4.7, 37, 4, 2)), 'blanco')]),
 'gen': ([], '', 'linea', 'c', [(J(ci(-6, 32, 2), ci(0, 32, 2), ci(6, 32, 2)), 'blanco')])}
TXT = 28
for k, (_, tipo, c, forma, dib) in K.items():
    fig = {'o': ci(0, 32, 18), 'c': rr(-18, 14, 36, 36, 6), 'r': po((0, 9), (23, 32), (0, 55), (-23, 32))}[forma]
    f.color('k.'+k, [(fig, c)] + [(d, cc or c) for d, cc in dib] + ([(f.palabra(tipo, 12, 'n', TXT, 47), 'gris')] if tipo else []), dx=TXT)
f.color('k.fin', [(ci(0, 24, 12), 'rojo'), (re_(-4, 20, 8, 8), 'blanco'), (f.palabra(di('Fin', 'End'), 14, 'b', 20, 29), 'tinta')], dx=TXT)
f.vacio('skip.k', 'colon.k', 'skip.fin', 'skip.mas', 'k.mas', 'k.nada', 'st.e', 'pi.e', 'st.s', 'pi.s')
for n in range(1, NM+1):
    for i, x in enumerate(CX[n]):
        ta = [] if i == 0 else [(f.rect(-26, 0, W-x+26, H+1), 'sup')]
        for g in ('st.e', 'pi.e'):
            b = '%s.%d.%d' % (g, n, i)
            f.color(b, ta + [(v(0, 0, H+1), 'linea')]); f.color(b+'.ini', ta + [(v(0, 32, H+1), 'linea')])
            f.color(b+'.fin', ([(f.rect(-26, 0, W-x+26, 38), 'sup')] if i else []) + [(v(0, 0, 24), 'linea')])
            f.color(b+'.mas', [(J(v(0, 0, 40), h(0, X1-x, 40)), 'linea')]); f.color(b+'.una', [(J(v(0, 0, 40), h(0, X1-x, 40), v(X1-x, 40, H+1)), 'linea')])
            f.color(b+'.nada', ta)
            for s in ('', '.ini', '.fin', '.mas', '.una', '.nada'): f.ancla[b+s] = x
        # salidas de una decisión: baja del centro, se abre y cada camino lleva su nombre
        for g in ('st.s', 'pi.s'):
            b = '%s.%d.%d' % (g, n, i)
            f.color(b, ([(f.rect(-26, 20, W-x+26, H-19), 'sup')] if i else []) + [(J(*([] if i else [v(X1-x, 0, 16)]), h(X1-x, 0, 16), v(0, 16, H+1)), 'linea')], dx=12); f.ancla[b] = x
f.clases.append('@K=[%s];' % ' '.join('k.'+k for k in K if k != 'gen'))
f.main += [f.t(r) for r in ["sub [@K skip.k] ‹:›' by colon.k;", "sub colon.k ‹ ›' by colon.k;", "sub [@K skip.k colon.k] ‹|›' by pi.e;", "sub [@K skip.k] @T' by skip.k;",
   "sub [k.fin skip.fin] ‹|›' by pi.e;", "sub [k.fin skip.fin] @T' by skip.fin;", "sub [k.mas k.nada skip.mas] ‹|›' by pi.e;", "sub [k.mas k.nada skip.mas] @T' by skip.mas;", "sub [st.e pi.e skip.e] ‹|›' by pi.e;", "sub [st.e pi.e skip.e] ‹ ›' by skip.e;"]]
f.vacio('skip.e')
pal = [(k, w) for k, o in K.items() for w in o[0]]
f.main += [f.t("sub [st.e pi.e skip.e] %s' %s %s‹:› by k.%s;" % (f.cadena(w[0]), f.cadena(w[1:]), sp, k)) for k, w in pal for sp in ('', '‹ › ')]
f.clases.append('@letra=[%s];' % ' '.join(g for c, g in f.nm.items() if c.isalnum()))
A, B, Z = di('fin', 'end'); fA, fB, fZ = ('[‹%s› ‹%s›]' % (x, x.upper()) for x in (A, B, Z))
FIN = fA + "' %s " + fB + ' ' + fZ   # «fin» sola; «Finalizar...» es un paso
f.main += [f.t("sub [st.e pi.e skip.e] " + FIN % 'lookup mGen' + " @letra;"), f.t("sub [st.e pi.e skip.e] %s' %s %s by k.fin;" % (fA, fB, fZ)), f.t("sub [st.e pi.e skip.e] ‹+›' by k.mas;"), f.t("sub [st.e pi.e skip.e] ‹.›' by k.nada;")]
f.pre.append('lookup mGen {\n' + '\n'.join('  sub %s by k.gen %s.nom;' % (g, g) for g in f.T) + '\n} mGen;')
f.main += ["sub [st.e pi.e skip.e] @T' lookup mGen;"]
f.lugar('nom', ['k.gen'], ["sub @nom_x ‹|›' by pi.e;"], ['colon.k'], saltea=False)
f.lugar('sal', ['st.s', 'pi.s'], ["sub @sal_x ‹|›' by pi.s;"])
f.multi('mSal', '‹-›', 'base.flu st.s'); f.multi('mMas', '‹+›', 'base.flu st.e k.mas'); f.multi('mNada', '‹.›', 'base.flu st.e k.nada')
f.pre.append(f.t('lookup mFin { sub ‹%s› by base.flu st.e k.fin; sub ‹%s› by base.flu st.e k.fin; } mFin;' % (A, A.upper())))
for k, w in pal: f.pre.append(f.t('lookup mK%s { sub ‹%s› by base.flu st.e k.%s; sub ‹%s› by base.flu st.e k.%s; } mK%s;' % (w.replace('ó', 'o') + str(pal.index((k, w))), w[0], k, w[0].upper(), k, w.replace('ó', 'o') + str(pal.index((k, w))))))
f.pre.append('lookup mPaso {\n' + '\n'.join('  sub %s by base.flu st.e k.gen %s.nom;' % (g, g) for g in f.T) + '\n} mPaso;')
f.multi('mEsp', '‹ ›', 'base.flu st.e skip.e')
f.pre.append(f.t('lookup mPipe { sub ‹|› by base.flu st.e pi.e; } mPipe;'))
f.arranca("sub ‹-›' lookup mSal;", "sub ‹+›' lookup mMas;", "sub ‹.›' lookup mNada;", "sub ‹|›' lookup mPipe;", *["sub %s' lookup mK%s %s %s‹:›;" % (f.cadena(w[0]), w.replace('ó', 'o') + str(i), f.cadena(w[1:]), sp) for i, (k, w) in enumerate(pal) for sp in ('', '‹ › ')],
          "sub ‹ ›' lookup mEsp;", "sub " + FIN % 'lookup mPaso' + " @letra;", "sub " + FIN % 'lookup mFin' + ";", "sub @T' lookup mPaso;")
f.contar('cE', 'st.e', 'pi.e', NM, lambda g, n, i: '%s.%d.%d' % (g, n, i)); f.contar('cS', 'st.s', 'pi.s', NM, lambda g, n, i: '%s.%d.%d' % (g, n, i))
E = ' '.join('%s.%d.%d' % (g, n, i) for n in range(1, NM+1) for i in range(n) for g in (('st.e', 'pi.e')))
f.clases.append('@E=[%s]; @Eini=[%s]; @Efin=[%s]; @Emas=[%s]; @Euna=[%s]; @Enada=[%s];' % (E, *[' '.join(x+s for x in E.split()) for s in ('.ini', '.fin', '.mas', '.una', '.nada')]))
f.mira('tr', ["sub @E' k.inicio by @Eini;", "sub @E' k.fin by @Efin;", "sub @E' k.mas by @Emas;", "sub @E' k.nada by @Enada;"], '@E k.inicio k.fin k.mas k.nada')
f.mira('un', ["ignore sub [@Emas @Euna] @Emas';", "sub @Emas' by @Euna;"], '@Emas @Euna')   # el tramo que sale del medio, una sola vez
f.armar('MaquetaFlow')
