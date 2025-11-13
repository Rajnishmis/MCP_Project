from pydantic import BaseModel, EmailStr

class User(BaseModel):
    name: str
    email: EmailStr
    dob: str  # YYYY-MM-DD
