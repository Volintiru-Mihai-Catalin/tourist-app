from enum import Enum
from pydantic import BaseModel, Field

class SafetyLevel(str, Enum):
    safe = 'SAFE'
    unsafe = 'UNSAFE'
    moderate = 'MODERATE'


class Category(str, Enum):
    monument = 'MONUMENT'
    landmark = 'LANDMARK'
    administrative = 'ADMINISTRATIVE'
    entertainment  = 'ENTERTAINMENT'


class AttractionCreate(BaseModel):
    city_id: int
    name: str = Field(max_length=60)
    description : str = Field(default='', max_length=255)
    latitude: float
    longitude: float
    category: Category
    safety_level: SafetyLevel


class AttractionRead(BaseModel):
    id: int
    city_id: int
    name: str = Field(max_length=60)
    description : str = Field(default='', max_length=255)
    latitude: float
    longitude: float
    category: Category
    safety_level: SafetyLevel

    class Config:
        from_attributes = True    
