
from pydantic import BaseModel, EmailStr, Field
from datetime import date
from typing import Literal


class StudentCreate(BaseModel):
    first_name: str = Field(min_length=2, max_length=100)
    last_name: str = Field(min_length=1, max_length=100)
    email: EmailStr
    mobile: str = Field(pattern=r"^[6-9]\d{9}$")
    date_of_birth: date
    gender: Literal["Male", "Female", "Other"]
    course: Literal["BCA", "BSc", "BCom", "MCA", "MBA", "BE"]
    address: str = Field(min_length=10)
    city: str = Field(min_length=2)
    state: str = Field(min_length=2)
    pincode: str = Field(pattern=r"^\d{6}$")
