from app.main import app

def test_health_check():
    client = app.test_client()
    response = client.get('/health')
    
    assert response.status_code == 200
    assert response.get_json() == {"status": "ok", "message": "API de IAS - Sistema en línea y funcionando (v1.1)"}