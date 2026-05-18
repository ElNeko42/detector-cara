# Detector de Caras — Control de Acceso

Sistema de reconocimiento facial para control de acceso. El backend (Python/FastAPI) analiza frames de la cámara y el frontend (Vue 3) muestra el resultado en tiempo real.

---

## Requisitos previos

- Python 3.9+
- Node.js 18+
- `cmake` instalado (necesario para compilar `dlib`, dependencia de `face_recognition`)

---

## Estructura del proyecto

```
detector cara/
├── backend/
│   ├── main.py
│   ├── recognizer.py
│   ├── requirements.txt
│   └── authorized/        ← fotos de usuarios autorizados (.jpg/.jpeg/.png)
└── frontend/
    ├── src/
    └── package.json
```

---

## Instalación

### Backend (Python)

```bash
cd backend

# Crear entorno virtual (recomendado)
python -m venv venv

# Activar entorno virtual
# Windows:
venv\Scripts\activate
# Linux/Mac:
source venv/bin/activate

# Instalar dependencias
pip install -r requirements.txt
```

### Frontend (Vue 3 + Vite)

```bash
cd frontend
npm install
```

---

## Agregar usuarios autorizados

Coloca una foto de cada usuario en `backend/authorized/`.  
El nombre del archivo (sin extensión) será el nombre que aparece en pantalla.

```
backend/authorized/
├── Juan.jpg
├── Maria.png
└── Carlos.jpeg
```

---

## Ejecución

Ambos servicios deben correr al mismo tiempo en terminales separadas.

### 1. Iniciar el backend

```bash
cd backend
venv\Scripts\activate          # activar entorno virtual (Windows)
uvicorn main:app --reload
```

El servidor queda disponible en: `http://localhost:8000`

### 2. Iniciar el frontend

```bash
cd frontend
npm run dev
```

La app queda disponible en: `http://localhost:5173`

---

## Comandos útiles

| Comando | Descripción |
|---|---|
| `uvicorn main:app --reload` | Backend en modo desarrollo (recarga automática) |
| `uvicorn main:app --host 0.0.0.0 --port 8000` | Backend accesible en red local |
| `npm run dev` | Frontend en modo desarrollo |
| `npm run build` | Compilar frontend para producción |
| `npm run preview` | Previsualizar build de producción |

---

## Cómo funciona

1. El frontend captura un frame de la cámara cada 1.5 segundos.
2. Lo envía como imagen JPEG al endpoint `POST /recognize` del backend.
3. El backend compara la cara detectada contra las fotos en `authorized/`.
4. Si la distancia es menor a `0.5` (configurable en `recognizer.py`), el acceso es concedido.
5. El frontend muestra el resultado: luz verde/roja, nombre del usuario y nivel de confianza.
