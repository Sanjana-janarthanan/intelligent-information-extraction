
from pathlib import Path

from fastapi import FastAPI, HTTPException
from fastapi.staticfiles import StaticFiles

from app.schemas import ExtractionRequest
from app.services.llm_service import extract_employee_information


# Find project directory
BASE_DIR = Path(__file__).resolve().parent

FRONTEND_DIR = BASE_DIR / "frontend"


# Create FastAPI application
app = FastAPI(
    title="Intelligent Information Extraction API",
    description="Extract employee information using Gemini AI",
    version="1.0.0"
)


# Health check endpoint
@app.get("/health")
def health_check():

    return {
        "status": "healthy",
        "message": "API is running"
    }


# Information extraction endpoint
@app.post("/extract")
def extract_information(request: ExtractionRequest):

    try:

        result = extract_employee_information(request.text)

        return {
            "success": True,
            "data": result
        }

    except ValueError as e:

        raise HTTPException(
            status_code=422,
            detail=str(e)
        )

    except Exception:

        raise HTTPException(
            status_code=502,
            detail="Information extraction failed. Please try again later."
        )


# Serve frontend files
# Keep this mount after the API routes.
app.mount(
    "/",
    StaticFiles(directory=str(FRONTEND_DIR), html=True),
    name="frontend"
)
