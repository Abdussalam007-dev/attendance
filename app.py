#https://github.com/Abdussalam007-dev/attendance.git

from fastapi import FastAPI, File, UploadFile, Header, HTTPException
import face_recognition
import numpy as np
import cv2
import os

API_KEY = "CHANGE_THIS_SECRET"

app = FastAPI()

@app.post("/recognize")
async def recognize_face(
    image: UploadFile = File(...),
    authorization: str = Header(None)
):
    if authorization != f"Bearer {API_KEY}":
        raise HTTPException(status_code=401, detail="Unauthorized")

    data = await image.read()
    img = np.frombuffer(data, np.uint8)
    frame = cv2.imdecode(img, cv2.IMREAD_COLOR)

    if frame is None:
        return {"status": "error", "message": "Invalid image"}

    # TEMP response (we will add real recognition next)
    return {
        "status": "success",
        "user_id": 1,
        "name": "Test User"
    }
