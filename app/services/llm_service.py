
from google import genai
from google.genai import errors
from dotenv import load_dotenv
from app.models import EmployeeExtraction

import os
import time


# Load environment variables
load_dotenv()

# Get Gemini API key
api_key = os.getenv("GEMINI_API_KEY")

if not api_key:
    raise ValueError("Gemini API key not found! Check your .env file.")

# Create Gemini client
client = genai.Client(api_key=api_key)


def extract_employee_information(text):

    # Step 1: Validate input
    if not text or not text.strip():
        raise ValueError("Input text cannot be empty!")

    # Step 2: Create prompt
    prompt = f"""
    You are an information extraction assistant.

    Extract the following information:
    - name
    - company
    - role
    - joining_year
    - skills

    Rules:
    - Do not invent information.
    - If information is missing, return null.
    - If skills are missing, return an empty list.
    - joining_year must be an integer or null.

    Input text:
    {text}
    """

    # Step 3: Call Gemini with structured output
    max_retries = 3

    for attempt in range(max_retries):
        try:
            response = client.models.generate_content(
                model="gemini-3.8-flash",
                contents=prompt,
                config={
                    "response_mime_type": "application/json",
                    "response_schema": EmployeeExtraction
                }
            )
            break

        except errors.ServerError:
            if attempt == max_retries - 1:
                raise

            wait_time = 2 ** attempt

            print(
                f"Gemini temporarily unavailable. "
                f"Retrying in {wait_time} seconds..."
            )

            time.sleep(wait_time)

    # Step 4: Get structured response
    employee = response.parsed

    if employee is None:
        raise ValueError("Gemini returned an empty structured response!")

    # Step 5: Validate and return dictionary
    if not isinstance(employee, EmployeeExtraction):
        employee = EmployeeExtraction.model_validate(employee)

    return employee.model_dump()
