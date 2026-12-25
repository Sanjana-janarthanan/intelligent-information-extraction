
# Intelligent Information Extraction

An AI-powered information extraction application that converts unstructured text into structured employee information using Google's Gemini API, Python, Pydantic and FastAPI.

## Overview

Extracting useful information from unstructured text manually can be time-consuming.

This project uses a Large Language Model (LLM) to identify and extract employee details from natural language text and convert them into structured JSON.

Users can enter text through a web interface and receive extracted information instantly.

## Features

- AI-powered information extraction using Gemini.
- Extract employee name, company, job role, joining year and skills.
- Structured JSON output.
- Pydantic data validation.
- Handles missing information without inventing values.
- Retry mechanism for temporary Gemini server errors.
- FastAPI backend integration.
- Interactive web interface.
- Copy extracted JSON results.
- Input validation and error handling.

## Tech Stack

| Technology | Purpose |
|---|---|
| Python | Backend development |
| Google Gemini API | LLM-based information extraction |
| FastAPI | REST API development |
| Pydantic | Data validation and schema management |
| HTML | Frontend structure |
| CSS | Frontend styling |
| JavaScript | Frontend functionality and API communication |
| Uvicorn | ASGI server |
| python-dotenv | Environment variable management |

## Project Structure

```text
intelligent-information-extraction/
│
├── app/
│   ├── services/
│   │   └── llm_service.py
│   ├── models.py
│   ├── schemas.py
│   └── tasks.py
│
├── frontend/
│   ├── index.html
│   ├── style.css
│   └── script.js
│
├── main.py
├── test_extraction_service.py
├── test_pydantic_extraction.py
├── requirements.txt
├── .env
├── .gitignore
└── README.md
```

## Installation and Setup

### 1. Clone the repository

```bash
git clone https://github.com/YOUR_USERNAME/intelligent-information-extraction.git
```

### 2. Navigate to the project

```bash
cd intelligent-information-extraction
```

### 3. Create a virtual environment

```bash
python -m venv venv
```

### 4. Activate the virtual environment

Windows PowerShell:

```powershell
venv\Scripts\Activate.ps1
```

### 5. Install dependencies

```bash
pip install -r requirements.txt
```

### 6. Configure Gemini API key

Create a `.env` file in the project root.

```env
GEMINI_API_KEY=your_gemini_api_key
```

Get an API key from:

https://aistudio.google.com/apikey

Never upload your API key to GitHub.

### 7. Run the application

```bash
uvicorn main:app --reload
```

### 8. Open the application

Frontend:

http://127.0.0.1:8000

API documentation:

http://127.0.0.1:8000/docs

Health check:

http://127.0.0.1:8000/health

## API Endpoint

### POST /extract

Extracts employee information from the provided text.

Request:

```json
{
    "text": "Sarah joined Microsoft as a Data Engineer in 2023. She knows Python, Spark and Azure."
}
```

Response:

```json
{
    "success": true,
    "data": {
        "name": "Sarah",
        "company": "Microsoft",
        "role": "Data Engineer",
        "joining_year": 2023,
        "skills": [
            "Python",
            "Spark",
            "Azure"
        ]
    }
}
```

## Extraction Workflow

1. User submits unstructured text.
2. FastAPI receives the extraction request.
3. Gemini API processes the text using an extraction prompt and response schema.
4. Gemini returns structured JSON.
5. Pydantic validates the extracted information.
6. FastAPI returns the structured response.
7. JavaScript displays the results in the frontend.

## Testing

Run the extraction service test:

```bash
python test_extraction_service.py
```

Run the Pydantic model test:

```bash
python test_pydantic_extraction.py
```

Test the API interactively using:

http://127.0.0.1:8000/docs

## Future Improvements

- Support multiple document formats such as PDF and DOCX.
- Extract information from resumes.
- Add batch document processing.
- Store extraction history in a database.
- Add user authentication.
- Deploy the application to a cloud platform.

## Author

Sanjana Janarthanan

GitHub: https://github.com/Sanjana-janarthanan
