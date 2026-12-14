from sqlalchemy import select
from sqlalchemy.orm import Session

from app.models.item import Item
from app.schemas.item import ItemCreate, ItemUpdate


class ItemRepository:
    def __init__(self, db: Session) -> None:
        self.db = db

    def create(self, item_in: ItemCreate) -> Item:
        item = Item(**item_in.model_dump())
        self.db.add(item)
        self.db.commit()
        self.db.refresh(item)
        return item

    def get_by_id(self, item_id: int) -> Item | None:
        return self.db.scalar(select(Item).where(Item.id == item_id))

    def list(self, *, skip: int, limit: int) -> list[Item]:
        statement = select(Item).order_by(Item.id).offset(skip).limit(limit)
        return list(self.db.scalars(statement).all())

    def update(self, item_id: int, item_in: ItemUpdate) -> Item | None:
        item = self.get_by_id(item_id)
        if item is None:
            return None

        for field, value in item_in.model_dump().items():
            setattr(item, field, value)

        self.db.commit()
        self.db.refresh(item)
        return item

    def delete(self, item_id: int) -> bool:
        item = self.get_by_id(item_id)
        if item is None:
            return False

        self.db.delete(item)
        self.db.commit()
        return True
