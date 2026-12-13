import os, sqlite3, uuid
from contextlib import closing
from flask import Flask, request, render_template_string, redirect, url_for, abort
app = Flask(__name__)
app.config['DATABASE'] = os.environ.get('DATABASE', 'tramites.db')
def db():
    c = sqlite3.connect(app.config['DATABASE']); c.row_factory = sqlite3.Row
    c.execute('CREATE TABLE IF NOT EXISTS expedientes (codigo TEXT PRIMARY KEY, asunto TEXT NOT NULL, estado TEXT NOT NULL, fecha TEXT DEFAULT CURRENT_TIMESTAMP)')
    return c
PAGE = '''<!doctype html><html lang="es"><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1"><title>Trámite documentario</title><style>body{font:17px system-ui;max-width:760px;margin:40px auto;padding:20px;background:#f1f5f9;color:#172554}section{background:white;padding:24px;margin:20px 0;border-radius:12px}input,button{font:inherit;padding:10px;margin:8px 0;max-width:90%}button{background:#1d4ed8;color:white;border:0;border-radius:6px}</style><h1>Trámite documentario</h1><p>Prototipo local · No ingresar datos personales.</p><section><h2>Registrar expediente</h2><form method="post" action="/registrar"><label>Asunto <input name="asunto" required maxlength="200"></label><button>Registrar</button></form></section><section><h2>Consultar expediente</h2><form action="/consulta"><label>Código <input name="codigo" required></label><button>Consultar</button></form>{% if expediente %}<p>Código: {{ expediente.codigo }}</p><p>Asunto: {{ expediente.asunto }}</p><p>Estado: {{ expediente.estado }}</p><p>Fecha: {{ expediente.fecha }}</p>{% elif buscado %}<p>No encontrado.</p>{% endif %}</section></html>'''
@app.get('/')
def index(): return render_template_string(PAGE)
@app.post('/registrar')
def registrar():
    asunto = request.form.get('asunto','').strip()
    if not asunto or len(asunto)>200: abort(400)
    codigo = uuid.uuid4().hex
    with closing(db()) as c, c:
        c.execute('INSERT INTO expedientes(codigo,asunto,estado) VALUES (?,?,?)',(codigo,asunto,'Recibido'))
    return redirect(url_for('consulta',codigo=codigo))
@app.get('/consulta')
def consulta():
    with closing(db()) as c:
        e=c.execute('SELECT * FROM expedientes WHERE codigo=?',(request.args.get('codigo',''),)).fetchone()
    return render_template_string(PAGE, expediente=e, buscado=True)
if __name__ == '__main__': app.run(host='127.0.0.1',port=5000)
