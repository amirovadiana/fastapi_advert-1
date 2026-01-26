import datetime
from decimal import Decimal
from typing import Optional
from pydantic import BaseModel, Field


class IdResponse(BaseModel):
    id: int


class CreateAdvertRequest(BaseModel):
    title: str = Field(min_length=1, max_length=150)
    description: str = Field(min_length=1, max_length=500)
    price: Decimal = Field(ge=0.01, max_digits=10, decimal_places=2)
    author: str = Field(min_length=1, max_length=80)


class BaseAdvertResponse(BaseModel):
    id: int
    title: str
    description: str
    price: Decimal
    author: str
    date_create: datetime.datetime

class GetAdvertResponse(BaseAdvertResponse):
    pass


class SearchAdvertResponse(BaseModel):
    adverts: list[dict]


class UpdateAdvertRequest(BaseModel):
    title: Optional[str] = Field(None, min_length=1, max_length=150)
    description: Optional[str] = Field(None, min_length=1, max_length=500)
    price: Optional[Decimal] = Field(None, ge=0.01, max_digits=10, decimal_places=2)
    author: Optional[str] = Field(None, min_length=1, max_length=80) 


class UpdateAdvertResponse(BaseAdvertResponse):
    pass
