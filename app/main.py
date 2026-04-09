from fastapi import FastAPI, UploadFile, File
import json
import re
import os

from services.ocr_service import OCRService
from services.extraction_service import ExtractionService
from services.grading_service import GradingService

from schemas.grading_schema import GradingResponse


app = FastAPI()


ocr_service = OCRService()
extraction_service = ExtractionService()
grading_service = GradingService()


@app.get("/")
def root():
    return {"message": "AI Grading Tool Running"}


@app.post("/grade", response_model=GradingResponse)
async def grade_pdf(file: UploadFile = File(...)):

    # Save uploaded file
    file_path = f"data/{file.filename}"

    with open(file_path, "wb") as f:
        f.write(await file.read())


    # =====================
    # Step 1 — OCR
    # =====================
    text = ocr_service.extract(file_path)

    print("\n================ OCR TEXT ================\n")
    print(text[:2000])


    # =====================
    # Step 2 — Extraction
    # =====================
    extracted = extraction_service.extract_answer(text)

    print("\n================ MISTRAL RESPONSE ================\n")
    print(extracted)


    # =====================
    # Step 3 — Parse JSON
    # =====================
    try:

        json_match = re.search(r'\{.*\}', extracted, re.DOTALL)

        if json_match:
            extracted_json = json.loads(json_match.group())
        else:
            return {
                "score": 0,
                "max_score": 5,
                "feedback": "Failed to extract answer",
                "missing_points": []
            }

        question = extracted_json["question"]
        answer = extracted_json["student_answer"]

    except Exception as e:

        return {
            "score": 0,
            "max_score": 5,
            "feedback": "Extraction parsing failed",
            "missing_points": []
        }


    # =====================
    # Step 4 — Grading
    # =====================
    result = grading_service.grade(
        question,
        answer
    )

    print("\n================ COHERE RESPONSE ================\n")
    print(result)


    # =====================
    # Step 5 — Parse Grading JSON
    # =====================
    try:

        json_match = re.search(r'\{.*\}', result, re.DOTALL)

        if json_match:
            grading_json = json.loads(json_match.group())
        else:
            grading_json = {
                "score": 0,
                "max_score": 5,
                "feedback": "Grading failed",
                "missing_points": []
            }

    except Exception:

        grading_json = {
            "score": 0,
            "max_score": 5,
            "feedback": "Grading parsing failed",
            "missing_points": []
        }


    return grading_json