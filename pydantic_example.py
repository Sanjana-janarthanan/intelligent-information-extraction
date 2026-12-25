
from pydantic import BaseModel

class Student(BaseModel):
    name: str
    age: int
    department: str

student = Student(
    name="Sarah",
    age=21,
    department="CSE"
)

print(student)
print(student.name)
print(student.age)
