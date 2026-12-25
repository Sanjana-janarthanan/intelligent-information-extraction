
from app.models import EmployeeExtraction

employee = EmployeeExtraction(
    name="Sarah",
    company="Microsoft",
    role="Data Engineer",
    joining_year=2023,
    skills=["Python", "Spark", "Azure"]
)

print(employee)

print(employee.model_dump())

print(employee.model_dump_json(indent=4))