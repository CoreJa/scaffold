from typing import Annotated

from fastapi import Depends, HTTPException, status

from scaffold_app.dependencies.app import AppStateDep
from scaffold_app.models.item import Item
from scaffold_app.repositories.item import InMemoryItemRepository
from scaffold_app.services.item import ItemService


def get_item_repository(app_state: AppStateDep) -> InMemoryItemRepository:
    return InMemoryItemRepository(app_state)


def get_item_service(item_repository: ItemRepositoryDep) -> ItemService:
    return ItemService(item_repository)


def get_item_by_id(item_id: str, item_service: ItemServiceDep) -> Item:
    item = item_service.get_item(item_id)
    if item is None:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail=f"Item '{item_id}' not found")
    return item


ItemRepositoryDep = Annotated[InMemoryItemRepository, Depends(get_item_repository)]
ItemServiceDep = Annotated[ItemService, Depends(get_item_service)]
ItemDep = Annotated[Item, Depends(get_item_by_id)]
