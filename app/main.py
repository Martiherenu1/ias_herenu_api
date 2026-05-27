import os
import psycopg2
from psycopg2.extras import RealDictCursor
# pyrefly: ignore [missing-import]
from flask import Flask, jsonify, request, render_template

app = Flask(__name__)

# Función para obtener la conexión a la base de datos
def get_db_connection():
    db_url = os.environ.get('DATABASE_URL')
    if not db_url:
        raise ValueError("Falta configurar la variable de entorno DATABASE_URL")
    
    conn = psycopg2.connect(db_url, cursor_factory=RealDictCursor)
    return conn

# Inicialización: Creamos la tabla si no existe
def init_db():
    try:
        # Solo intentamos crear la tabla si la variable está configurada
        if os.environ.get('DATABASE_URL'):
            conn = get_db_connection()
            cur = conn.cursor()
            cur.execute('''
                CREATE TABLE IF NOT EXISTS usuarios (
                    id SERIAL PRIMARY KEY,
                    nombre VARCHAR(100) NOT NULL,
                    email VARCHAR(100) UNIQUE NOT NULL
                );
            ''')
            conn.commit()
            cur.close()
            conn.close()
    except Exception as e:
        print(f"Error al inicializar la DB: {e}")

# Ejecutamos la inicialización al arrancar la app
init_db()

@app.route('/', methods=['GET'])
def index():
    return render_template('index.html')

# Endpoint 1: Healthcheck (Requisito mínimo)
@app.route('/health', methods=['GET'])
def health_check():
    return jsonify({"status": "ok", "message": "API de IAS - Sistema en línea y funcionando (v1.1)"}), 200


# Endpoint 2: Obtener usuarios desde Postgres
@app.route('/users', methods=['GET'])
def get_users():
    try:
        conn = get_db_connection()
        cur = conn.cursor()
        cur.execute('SELECT * FROM usuarios;')
        usuarios = cur.fetchall()
        cur.close()
        conn.close()
        return jsonify({"users": usuarios}), 200
    except Exception as e:
        return jsonify({"error": str(e)}), 500


# Endpoint 3: Crear un usuario en Postgres
@app.route('/users', methods=['POST'])
def create_user():
    data = request.get_json()
    if not data or 'nombre' not in data or 'email' not in data:
        return jsonify({"error": "Faltan datos obligatorios (nombre, email)"}), 400
    
    try:
        conn = get_db_connection()
        cur = conn.cursor()
        cur.execute(
            'INSERT INTO usuarios (nombre, email) VALUES (%s, %s) RETURNING id, nombre, email;',
            (data['nombre'], data['email'])
        )
        nuevo_usuario = cur.fetchone()
        conn.commit()
        cur.close()
        conn.close()
        print("Usuario creado con éxito", nuevo_usuario['nombre'], nuevo_usuario['email']  )
        return jsonify({"message": "Usuario creado con éxito", "data": nuevo_usuario}), 201
    except psycopg2.IntegrityError:
        return jsonify({"error": "El email ya está registrado"}), 409
    except Exception as e:
        return jsonify({"error": str(e)}), 500


# Endpoint 4: Eliminar un usuario por ID
@app.route('/users/<int:user_id>', methods=['DELETE'])
def delete_user(user_id):
    try:
        conn = get_db_connection()
        cur = conn.cursor()
        cur.execute('DELETE FROM usuarios WHERE id = %s RETURNING id;', (user_id,))
        deleted = cur.fetchone()
        conn.commit()
        cur.close()
        conn.close()

        if deleted:
            return jsonify({"message": f"Usuario {user_id} eliminado con éxito"}), 200
        else:
            return jsonify({"error": "Usuario no encontrado"}), 404
    except Exception as e:
        return jsonify({"error": str(e)}), 500


# Endpoint 5: Modificar un usuario por ID
@app.route('/users/<int:user_id>', methods=['PUT'])
def update_user(user_id):
    data = request.get_json()
    if not data:
        return jsonify({"error": "No se enviaron datos para actualizar"}), 400

    try:
        conn = get_db_connection()
        cur = conn.cursor()

        # Construimos la query dinámicamente según los campos enviados
        campos = []
        valores = []
        if 'nombre' in data:
            campos.append('nombre = %s')
            valores.append(data['nombre'])
        if 'email' in data:
            campos.append('email = %s')
            valores.append(data['email'])

        if not campos:
            return jsonify({"error": "Debe enviar al menos 'nombre' o 'email'"}), 400

        valores.append(user_id)
        # Le avisamos a Bandit que esta concatenación es segura
        query = f"UPDATE usuarios SET {', '.join(campos)} WHERE id = %s RETURNING id, nombre, email;"  # nosec B608
        cur.execute(query, valores)
        updated = cur.fetchone()
        conn.commit()
        cur.close()
        conn.close()

        if updated:
            return jsonify({"message": "Usuario actualizado con éxito", "data": updated}), 200
        else:
            return jsonify({"error": "Usuario no encontrado"}), 404
    except psycopg2.IntegrityError:
        return jsonify({"error": "El email ya está registrado por otro usuario"}), 409
    except Exception as e:
        return jsonify({"error": str(e)}), 500


if __name__ == '__main__':
    # Uso de variable de entorno para evitar el debug=True hardcodeado
    debug_mode = os.environ.get('DEBUG', 'False').lower() in ['true', '1', 't']
    app.run(host='0.0.0.0', port=5000, debug=debug_mode)  # nosec B104