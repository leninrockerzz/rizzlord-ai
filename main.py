from fastapi import FastAPI, UploadFile, File
from services.rizz_generator import generate_rizz
from services.cringe_filter import anti_cringe
from services.vision import extract_text
from services.mood_detector import detect_mood
import shutil

app = FastAPI()

@app.get("/")
def home():
    return {"message": "Rizzlord is alive"}

@app.post("/chat")
async def chat(message: str):
    mood = detect_mood(message)
    rizz = generate_rizz(
        user_personality="funny but shy",
        crush_personality="dry texter",
        message=message,
        mood=mood
    )

    final = anti_cringe(rizz)

    return {
        "mood" : mood,
        "reply" : final
    }

@app.post("/screenshot")
async def screenshot(file: UploadFile = File(...)):
    path = f"temp_{file.filename}"
    with open(path, "wb") as buffer:
        shutil.copyfileobj(file.file, buffer)

    text = extract_text(path)
    mood = detect_mood(text)
    rizz = generate_rizz(
        "funny", "dry", text, mood
    )

    return {
        "extracted_text":text,
        "reply" : rizz
    }