from sqlalchemy.orm import Session

from app.models.item import Item
from app.repositories.item_repository import ItemRepository
from app.schemas.item import ItemCreate, ItemUpdate


class ItemService:
    def __init__(self, db: Session) -> None:
        self.repository = ItemRepository(db)

    def create_item(self, item_in: ItemCreate) -> Item:
        return self.repository.create(item_in)

    def get_item(self, item_id: int) -> Item | None:
        return self.repository.get_by_id(item_id)

    def list_items(self, *, skip: int, limit: int) -> list[Item]:
        return self.repository.list(skip=skip, limit=limit)

    def update_item(self, item_id: int, item_in: ItemUpdate) -> Item | None:
        return self.repository.update(item_id, item_in)

    def delete_item(self, item_id: int) -> bool:
        return self.repository.delete(item_id)
