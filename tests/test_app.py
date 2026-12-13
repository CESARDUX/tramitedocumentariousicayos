from app import app

def test_registro(tmp_path):
    app.config.update(TESTING=True,DATABASE=str(tmp_path/'test.db'))
    c=app.test_client()
    assert c.get('/').status_code==200
    r=c.post('/registrar',data={'asunto':'Solicitud de prueba'},follow_redirects=True)
    assert r.status_code==200 and b'Solicitud de prueba' in r.data and b'Recibido' in r.data
    assert c.post('/registrar',data={'asunto':' '}).status_code==400
    assert b'No encontrado' in c.get('/consulta?codigo=inexistente').data
