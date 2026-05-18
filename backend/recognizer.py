import os
import cv2
import numpy as np
from PIL import Image
import io

AUTHORIZED_DIR = os.path.join(os.path.dirname(__file__), "authorized")
MIN_SIMILARITY = 60
MAX_DISTANCE = 150
CONFIDENCE_THRESHOLD = MAX_DISTANCE * (1 - MIN_SIMILARITY / 100)

cascade = cv2.CascadeClassifier(cv2.data.haarcascades + "haarcascade_frontalface_default.xml")


def _augment(face):
    variants = [face]
    variants.append(cv2.flip(face, 1))
    for alpha in [0.75, 0.9, 1.1, 1.25]:
        variants.append(np.clip(face * alpha, 0, 255).astype(np.uint8))
    for angle in [-10, -5, 5, 10]:
        M = cv2.getRotationMatrix2D((100, 100), angle, 1.0)
        variants.append(cv2.warpAffine(face, M, (200, 200)))
    return variants


def _load_training_data():
    faces = []
    labels = []
    names = {}
    label_id = 0

    for user_folder in os.listdir(AUTHORIZED_DIR):
        folder_path = os.path.join(AUTHORIZED_DIR, user_folder)
        if not os.path.isdir(folder_path):
            continue

        name = user_folder
        names[label_id] = name

        for filename in os.listdir(folder_path):
            if not filename.lower().endswith((".jpg", ".jpeg", ".png")):
                continue
            path = os.path.join(folder_path, filename)

            img = cv2.imread(path, cv2.IMREAD_GRAYSCALE)
            if img is None:
                continue

            detected = cascade.detectMultiScale(img, scaleFactor=1.1, minNeighbors=3)
            if len(detected) == 0:
                continue

            x, y, w, h = detected[0]
            face_roi = cv2.resize(img[y:y+h, x:x+w], (200, 200))

            for variant in _augment(face_roi):
                faces.append(variant)
                labels.append(label_id)

        label_id += 1

    return faces, labels, names


def recognize_face(image_bytes: bytes) -> dict:
    img_array = np.frombuffer(image_bytes, np.uint8)
    img = cv2.imdecode(img_array, cv2.IMREAD_GRAYSCALE)

    if img is None:
        return {"authorized": False, "user": None, "face_detected": False}

    detected = cascade.detectMultiScale(img, scaleFactor=1.1, minNeighbors=5, minSize=(80, 80))

    if len(detected) == 0:
        return {"authorized": False, "user": None, "face_detected": False}

    if len(detected) > 1:
        return {"authorized": False, "user": None, "face_detected": True, "multiple_faces": True, "face_box": None}

    faces, labels, names = _load_training_data()

    if not faces:
        return {"authorized": False, "user": None, "face_detected": True}

    recognizer = cv2.face.LBPHFaceRecognizer_create()
    recognizer.train(faces, np.array(labels))

    x, y, w, h = detected[0]
    face_box = {"x": int(x), "y": int(y), "w": int(w), "h": int(h)}
    face_roi = cv2.resize(img[y:y+h, x:x+w], (200, 200))
    label_pred, confidence = recognizer.predict(face_roi)
    similarity = round(max(0, (1 - confidence / MAX_DISTANCE) * 100), 1)
    print(f"[DEBUG] confidence={confidence:.1f} similarity={similarity}% threshold={MIN_SIMILARITY}%")

    if confidence < CONFIDENCE_THRESHOLD:
        name = names.get(label_pred, "Desconocido")
        return {"authorized": True, "user": name, "face_detected": True, "confidence": similarity, "face_box": face_box}

    return {"authorized": False, "user": None, "face_detected": True, "confidence": similarity, "face_box": face_box}
