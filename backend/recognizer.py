import os
import face_recognition
import numpy as np
from PIL import Image
import io

AUTHORIZED_DIR = os.path.join(os.path.dirname(__file__), "authorized")
THRESHOLD = 0.5

def load_authorized_faces():
    known_encodings = []
    known_names = []

    for filename in os.listdir(AUTHORIZED_DIR):
        if not filename.lower().endswith((".jpg", ".jpeg", ".png")):
            continue
        path = os.path.join(AUTHORIZED_DIR, filename)
        image = face_recognition.load_image_file(path)
        encodings = face_recognition.face_encodings(image)
        if encodings:
            known_encodings.append(encodings[0])
            known_names.append(os.path.splitext(filename)[0])

    return known_encodings, known_names


def recognize_face(image_bytes: bytes):
    image = face_recognition.load_image_file(io.BytesIO(image_bytes))
    face_locations = face_recognition.face_locations(image)
    face_encodings = face_recognition.face_encodings(image, face_locations)

    if not face_encodings:
        return {"authorized": False, "user": None, "face_detected": False}

    known_encodings, known_names = load_authorized_faces()

    if not known_encodings:
        return {"authorized": False, "user": None, "face_detected": True}

    for encoding in face_encodings:
        distances = face_recognition.face_distance(known_encodings, encoding)
        best_index = int(np.argmin(distances))
        best_distance = distances[best_index]

        if best_distance <= THRESHOLD:
            return {
                "authorized": True,
                "user": known_names[best_index],
                "face_detected": True,
                "confidence": round((1 - best_distance) * 100, 1),
            }

    return {"authorized": False, "user": None, "face_detected": True, "confidence": None}
