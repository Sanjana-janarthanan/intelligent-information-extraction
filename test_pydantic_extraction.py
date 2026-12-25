
from app.models import EmployeeExtraction

# Test 1: All information available
employee1 = EmployeeExtraction(
    name="Sarah",
    company="Microsoft",
    role="Data Engineer",
    joining_year=2023,
    skills=["Python", "Azure"]
)

print("Test 1:")
print(employee1.model_dump())


# Test 2: Missing information
employee2 = EmployeeExtraction(
    name="John",
    company="Google"
)

print("\nTest 2:")
print(employee2.model_dump())


# Test 3: JSON conversion
print("\nTest 3:")
print(employee1.model_dump_json(indent=4))
