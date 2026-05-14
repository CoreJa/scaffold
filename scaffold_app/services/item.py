from datetime import UTC, datetime
from uuid import uuid4

from scaffold_app.models.item import Item, ItemCreate, ItemUpdate
from scaffold_app.repositories.item import InMemoryItemRepository


class ItemService:
    def __init__(self, item_repository: InMemoryItemRepository):
        self._item_repository = item_repository

    def list_items(self) -> list[Item]:
        return self._item_repository.list_items()

    def get_item(self, item_id: str) -> Item | None:
        return self._item_repository.get_item(item_id)

    def create_item(self, payload: ItemCreate) -> Item:
        item = Item(item_id=uuid4().hex, **payload.model_dump())
        return self._item_repository.save_item(item)

    def update_item(self, item: Item, payload: ItemUpdate) -> Item:
        updated_item = item.model_copy(
            update={
                **payload.model_dump(exclude_unset=True),
                "updated_at": datetime.now(UTC),
            }
        )
        return self._item_repository.save_item(updated_item)

    def delete_item(self, item_id: str) -> None:
        self._item_repository.delete_item(item_id)
