from unittest.mock import patch, MagicMock
from app.main import app

# Con @patch "interceptamos" la función que se conecta a Postgres
@patch('app.main.get_db_connection')
def test_get_users(mock_get_db_connection):
    # Simulamos que la base de datos nos responde con una lista de usuarios ficticia
    mock_conn = MagicMock()
    mock_cursor = MagicMock()
    mock_cursor.fetchall.return_value = [{"id": 1, "nombre": "IAS Empleado", "email": "test@ias.com"}]
    mock_conn.cursor.return_value = mock_cursor
    mock_get_db_connection.return_value = mock_conn
    
    client = app.test_client()
    response = client.get('/users')
    
    # Verificamos que la API no se rompa y devuelva los datos
    assert response.status_code == 200
    assert "users" in response.get_json()