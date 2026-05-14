from scaffold_app.models.app import AppState
from scaffold_app.models.item import Item


class InMemoryItemRepository:
    def __init__(self, app_state: AppState):
        self._app_state = app_state

    def list_items(self) -> list[Item]:
        return sorted(self._app_state.items.values(), key=lambda item: item.created_at)

    def get_item(self, item_id: str) -> Item | None:
        return self._app_state.items.get(item_id)

    def save_item(self, item: Item) -> Item:
        self._app_state.items[item.item_id] = item
        return item

    def delete_item(self, item_id: str) -> None:
        self._app_state.items.pop(item_id, None)
