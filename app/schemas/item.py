from decimal import Decimal

from pydantic import BaseModel, ConfigDict, Field


class ItemCreate(BaseModel):
    name: str = Field(min_length=1, max_length=100)
    description: str | None = None
    price: Decimal = Field(gt=0, max_digits=10, decimal_places=2)


class ItemUpdate(ItemCreate):
    pass


class ItemRead(ItemCreate):
    id: int

    model_config = ConfigDict(from_attributes=True)
