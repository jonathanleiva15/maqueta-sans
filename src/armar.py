# Arma las fuentes en los dos idiomas y la página: python src/armar.py
import os, subprocess, sys
D = os.path.dirname(os.path.abspath(__file__))
FECHA = '1798416000'   # la fecha que queda en las fuentes: fija, así rearmarlas sin cambios da los mismos archivos
for idioma in ('es', 'en'):
    for f in ('pantalla.py', 'chat.py', 'flow.py'):
        subprocess.run([sys.executable, os.path.join(D, f)], check=True, env={**os.environ, 'IDIOMA': idioma, 'SOURCE_DATE_EPOCH': FECHA, 'PYTHONIOENCODING': 'utf-8'})
subprocess.run([sys.executable, os.path.join(D, 'pagina.py')], check=True)
