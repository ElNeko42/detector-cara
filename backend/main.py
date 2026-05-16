from fastapi import FastAPI, UploadFile, File
from fastapi.middleware.cors import CORSMiddleware
from recognizer import recognize_face

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:5173"],
    allow_methods=["POST"],
    allow_headers=["*"],
)


@app.post("/recognize")
async def recognize(file: UploadFile = File(...)):
    image_bytes = await file.read()
    result = recognize_face(image_bytes)
    return result
