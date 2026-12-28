# Arma ../index.html desde pagina.html: mete las fuentes, los ejemplos y los números que salen de los archivos.
import base64, json, os, re
from fontTools.ttLib import TTFont
D = os.path.dirname(os.path.abspath(__file__)); L = lambda *a: open(os.path.join(D, *a), 'rb').read()
F = [('p', 'Maqueta Pantalla', 'MaquetaPantalla'), ('s', 'Maqueta Chat', 'MaquetaChat'), ('f', 'Maqueta Flow', 'MaquetaFlow')]
FU = os.path.join('..', 'fuentes', 'es')
cara = lambda nom, dat, mas='': '@font-face{font-family:"%s";src:url(data:font/woff2;base64,%s) format("woff2")%s}' % (nom, base64.b64encode(dat).decode(), mas)
css = [cara('Chivo', L('letras', 'chivo.woff2'), ';font-weight:100 900;font-display:swap'), cara('Chivo Mono', L('letras', 'chivo-mono.woff2'), ';font-weight:100 900;font-display:swap')]
num = {}
for k, nom, a in F:
    css += [cara(nom, L(FU, a+'.woff2')), cara(nom+' Oscura', L(FU, a+'-oscura.woff2'))]
    t = TTFont(os.path.join(D, FU, a+'.woff2')); num[k] = {'glifos': len(t.getGlyphOrder()), 'pasadas': len(t['GSUB'].table.LookupList.Lookup), 'peso': len(L(FU, a+'.woff2'))}
h = L('pagina.html').decode(); ej = json.loads(L('ejemplos.json')); js = lambda x: json.dumps(x, ensure_ascii=False).replace('<', '\\x3c')
def pon(a, b):
    global h
    assert h.count(a) == 1, a
    h = h.replace(a, b)
pon('/*FUENTES*/', '\n'.join(css)); pon('/*NUMEROS*/{}', js(num))
for k, _, _ in F: pon('/*EJ_%s*/[]' % k.upper(), js(ej[k]))
sal = os.path.join(D, '..', 'index.html'); open(sal, 'w', encoding='utf-8', newline='\n').write(h); print(len(h), num)
