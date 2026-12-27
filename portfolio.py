
from datetime import datetime

from pydantic import BaseModel, ConfigDict, Field, HttpUrl


class PortfolioVideoCreate(BaseModel):
    title: str = Field(max_length=150)
    description: str | None = None
    video_url: HttpUrl


class PortfolioUpdate(BaseModel):
    title: str = Field(max_length=150)
    description: str | None = None


class PortfolioResponse(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    organiser_id: int
    title: str
    description: str | None
    media_type: str
    media_url: str
    created_at: datetime
