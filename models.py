from datetime import date as Date
from pydantic import BaseModel, ConfigDict, Field


class Item(BaseModel):
    model_config = ConfigDict(str_strip_whitespace=True, extra='forbid')

    item_name: str = Field(min_length=1)
    category: str = Field(min_length=1)
    brand: str = Field(min_length=1)
    color: str = Field(min_length=1)
    location: str = Field(min_length=1)
    date: Date
    description: str = ''


class ItemResponse(Item):
    id: int


class Match(BaseModel):
    found_item: ItemResponse
    score: int = Field(ge=0, le=100)
    status: str
