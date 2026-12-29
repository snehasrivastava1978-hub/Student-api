from pydantic import BaseModel, Field

class Students(BaseModel):
    id: int
    name: str = Field(min_length = 2)
    course: str
    semester: int = Field(ge = 1, le = 8)
    email: str | None = None
