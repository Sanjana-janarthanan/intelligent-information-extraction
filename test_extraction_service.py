
from app.services.llm_service import extract_employee_information

text = """
Sarah works at Microsoft as a Data Engineer.
She joined the company in 2023.
She knows Python, Spark and Azure.
"""

try:
    result = extract_employee_information(text)

    print("\nStructured Employee Information:")
    print(result)

    print("\nName:", result["name"])
    print("Company:", result["company"])
    print("Role:", result["role"])
    print("Joining Year:", result["joining_year"])
    print("Skills:", result["skills"])

except Exception as e:
    print("\nError occurred:")
    print(e)