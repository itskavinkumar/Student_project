from pydantic import BaseModel

class Student(BaseModel):
    id: int
    name: str
    maths: int
    science: int
