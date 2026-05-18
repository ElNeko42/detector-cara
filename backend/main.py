from fastapi import FastAPI, UploadFile, File
from fastapi.middleware.cors import CORSMiddleware
from recognizer import recognize_face, _load_training_data, cascade
import cv2
import numpy as np

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:5173"],
    allow_methods=["POST", "GET"],
    allow_headers=["*"],
)


@app.post("/recognize")
async def recognize(file: UploadFile = File(...)):
    image_bytes = await file.read()
    result = recognize_face(image_bytes)
    return result


@app.get("/debug")
async def debug():
    faces, labels, names = _load_training_data()
    return {
        "training_faces_loaded": len(faces),
        "names": names,
        "message": "ok" if faces else "No se detectaron caras en las fotos de authorized/"
    }
