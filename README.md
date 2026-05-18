# Detector de Caras

Proyecto de control de acceso con reconocimiento facial en tiempo real.

## Ejecutar

Backend:
```bash
cd backend
py -3.13 -m uvicorn main:app --reload --port 8000
```

Frontend:
```bash
cd frontend
npm run dev
```

Abrir: `http://localhost:5173`

## Carpetas de fotos (lo importante)

Las fotos de personas autorizadas van en `backend/authorized/`.
Cada persona debe tener su propia carpeta, y el nombre de la carpeta será el nombre mostrado en pantalla.

```text
backend/authorized/
├── fran/
│   ├── foto1.jpg
│   ├── foto2.jpg
│   └── foto3.jpg
└── pedro/
    ├── foto1.jpg
    └── foto2.jpg
```

## Mientras mas fotos, mas precision

El sistema entrena con esas imagenes al arrancar.
Si pones mas fotos por persona, el reconocimiento mejora porque aprende mas angulos y condiciones de luz.

- 1 foto: precision basica
- 2 a 3 fotos: buen nivel (minimo recomendado)
- 5 o mas: precision alta

Consejo: usar fotos nítidas, con buena luz, y variar un poco angulo/expresion.
