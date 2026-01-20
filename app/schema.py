import datetime
from decimal import Decimal
from typing import Optional
from pydantic import BaseModel, field_validator, Field


class IdResponse(BaseModel):
    id: int


class BaseAdvertRequest(BaseModel):
    title: str
    description: str
    price: Optional[Decimal] = Field(ge=0, max_digits=10, decimal_places=2,
                           description='Price must be a decimal number greater than 0, 2 digits after the decimal point')
    author: str

    @field_validator('title')
    @classmethod
    def secure_title(cls, value: str):
        if len(value) > 150:
            raise ValueError('Title is too long')
        return value
    
    @field_validator('description')
    @classmethod
    def secure_description(cls, value: str):
        if len(value) > 500:
            raise ValueError('Description is too long')
        return value


class CreateArvertRequest(BaseAdvertRequest):
    pass


class GetAdvertResponse(BaseModel):
    id: int
    title: str
    description: str
    price: Decimal
    author: str
    date_create: datetime.datetime


class SearchAdvertResponse(BaseModel):
    adverts: list[int]


class UpdateArvertRequest(BaseAdvertRequest):
    title: str | None = None
    description: str | None = None
    price: Decimal | None = None
    author: str | None = None
