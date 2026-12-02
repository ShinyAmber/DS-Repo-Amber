from datetime import date
from enum import Enum

from pydantic import BaseModel


class Hair(str, Enum):
    BLOND_HAIR = "BLOND_HAIR"
    BROWN_HAIR = "BROWN_HAIR"
    REDHEAD = "REDHEAD"


class Address(BaseModel):
    street_address: str
    postal_code: str
    city: str
    country: str


class Person(BaseModel):
    first_name: str
    last_name: str
    glasses: bool
    hair: Hair
    birthdate: date
    interests: list[str]
    address: Address
