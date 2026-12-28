# API de Gestión de Usuarios - Implementación y Actualización de Software

Este proyecto es una API RESTful simple desarrollada con Flask que permite gestionar usuarios interactuando con una base de datos PostgreSQL. El proyecto cumple con los requisitos de seguridad, arquitectura y despliegue definidos en la asignatura Implementación y Actualización de Software.

## 📋 Características

*   **API RESTful**: endpoints para CRUD de usuarios.
*   **Base de Datos**: persistencia de datos en PostgreSQL.
*   **Seguridad**: configuración mediante variables de entorno (no hardcodeo de secretos).
*   **Despliegue**: preparado para entornos cloud como Render.

## 🚀 Instalación

1.  **Clonar el repositorio**:
    ```bash
    git clone <url-del-repositorio>
    cd ias_herenu_api
    ```

2.  **Crear y activar un entorno virtual**:
    ```bash
    python -m venv venv
    .\venv\Scripts\activate
    ```

3.  **Actualizar pip**:
    ```bash
    python -m pip install --upgrade pip setuptools wheel
    ```

4.  **Instalar dependencias**:
    ```bash
    pip install -r requirements.txt
    pip install -r requirements-dev.txt
    ```

## ⚙️ Configuración

El proyecto utiliza variables de entorno para su configuración. Debes definir las siguientes en tu shell. Los valores son de ejemplo: usá los de tu propia base.

En PowerShell (Windows):

```powershell
$env:DATABASE_URL="postgresql://usuario:clave@host:5432/base"
$env:DEBUG="True"
```

En Linux o macOS:

```bash
export DATABASE_URL="postgresql://usuario:clave@host:5432/base"
export DEBUG="True"
```

## 🏃‍♂️ Ejecución

Para iniciar la API en modo desarrollo:

```bash
python app/main.py
```

La API estará disponible en `http://localhost:5000`.

## 🧪 Testing

Desde otro terminal (asegúrate de tener el entorno virtual activado):

1.  **Ejecutar todos los tests**:
    ```bash
    PYTHONPATH=. pytest tests/
    ```

2.  **Ejecutar solo los tests unitarios**:
    ```bash
    PYTHONPATH=. pytest tests/unit/
    ```

3.  **Ejecutar solo los tests de integración**:
    ```bash
    PYTHONPATH=. pytest tests/integration/
    ```

## 🔄 Integración y entrega continua

Dos pipelines de GitHub Actions corren en cada pull request y en cada merge:

- **develop** (`dev-pipeline.yml`): análisis de seguridad con Bandit, pruebas unitarias y de integración, y, al mergear, despliegue en el entorno DEV de Render.
- **main** (`main-pipeline.yml`): los mismos controles para QA y, al mergear, despliegue en QA y producción.

## 🔍 Endpoints disponibles

### GET /

Muestra la pantalla principal de la aplicación.

### GET /users

Obtiene la lista de usuarios registrados.

### POST /users

Registra un nuevo usuario.

**Body de ejemplo:**
```json
{
    "nombre": "Juan Perez",
    "email": "[EMAIL_ADDRESS]"
}
```

## 🔐 Consideraciones de Seguridad

*   **No hardcodear secretos**: toda la configuración sensible se maneja mediante variables de entorno.
*   **Validación de datos**: se validan los campos obligatorios en el endpoint de creación.
*   **Manejo de errores**: se capturan excepciones específicas como `IntegrityError` para un feedback claro al usuario.

## 🔧 Tecnologías Utilizadas

*   **Framework**: Flask 3.0.3
*   **Base de Datos**: PostgreSQL
*   **Cliente PostgreSQL**: psycopg2
*   **Herramientas de Desarrollo**: Pytest (tests), Bandit (análisis estático de seguridad).