from fastapi import FastAPI, UploadFile, File
from backend.reviewer import review_code

app = FastAPI(title="AI Code Review Assistant")

@app.post("/review")
async def review(file: UploadFile = File(...)):
    code = (await file.read()).decode("utf-8")
    feedback = review_code(code)
    return {"feedback": feedback}