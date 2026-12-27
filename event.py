
from datetime import datetime

from pydantic import BaseModel, ConfigDict, Field


class EventCreate(BaseModel):
    event_name: str = Field(max_length=150)
    description: str
    category: str = Field(max_length=100)
    location: str = Field(max_length=200)
    event_date: datetime
    budget: int = Field(gt=0)


class EventUpdate(BaseModel):
    event_name: str = Field(max_length=150)
    description: str
    category: str = Field(max_length=100)
    location: str = Field(max_length=200)
    event_date: datetime
    budget: int = Field(gt=0)


class EventResponse(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    organiser_id: int
    event_name: str
    description: str
    category: str
    location: str
    event_date: datetime
    budget: int
    created_at: datetime
