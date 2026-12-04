import re
import uuid

from fastapi import HTTPException
from pydantic import BaseModel, EmailStr, validator
from typing import Optional

#########################
# BLOCK WITH API MODELS #
#########################


LETTER_MATCH_PATTERN = re.compile(r"^[а-яА-Яa-zA-Z\-]+$")
PHONE_MATCH_PATTERN = re.compile(r"^\+?[0-9\s\-()]{7,20}$")


class TunedModel(BaseModel):
    class Config:
        """tells pydantic to convert even non dict obj to json"""

        orm_mode = True


class ShowUser(TunedModel):
    user_id: uuid.UUID
    name: str
    surname: str
    email: EmailStr
    is_active: bool
    phone: Optional[str] = None


class UserCreate(BaseModel):
    name: str
    surname: str
    email: EmailStr
    phone: Optional[str] = None

    @validator("phone")
    def validate_phone(cls, value):
        if value is None or value.strip() == "":
            return None
        value = value.strip()
        if not PHONE_MATCH_PATTERN.match(value):
            raise HTTPException(
                status_code=422, detail="Phone has invalid format"
            )
        return value

    @validator("name")
    def validate_name(cls, value):
        if not LETTER_MATCH_PATTERN.match(value):
            raise HTTPException(
                status_code=422, detail="Name should contains only letters"
            )
        return value

    @validator("surname")
    def validate_surname(cls, value):
        if not LETTER_MATCH_PATTERN.match(value):
            raise HTTPException(
                status_code=422, detail="Surname should contains only letters"
            )
        return value
