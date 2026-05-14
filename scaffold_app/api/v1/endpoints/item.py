from fastapi import APIRouter, Response, status

from scaffold_app.dependencies.item import ItemDep, ItemServiceDep
from scaffold_app.models.item import Item, ItemCreate, ItemUpdate

router = APIRouter(prefix="/items", tags=["items"])


@router.get("", response_model=list[Item])
def list_items(item_service: ItemServiceDep) -> list[Item]:
    return item_service.list_items()


@router.post("", response_model=Item, status_code=status.HTTP_201_CREATED)
def create_item(payload: ItemCreate, item_service: ItemServiceDep) -> Item:
    return item_service.create_item(payload)


@router.get("/{item_id}", response_model=Item)
def get_item(item: ItemDep) -> Item:
    return item


@router.patch("/{item_id}", response_model=Item)
def update_item(payload: ItemUpdate, item: ItemDep, item_service: ItemServiceDep) -> Item:
    return item_service.update_item(item, payload)


@router.delete("/{item_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_item(item: ItemDep, item_service: ItemServiceDep) -> Response:
    item_service.delete_item(item.item_id)
    return Response(status_code=status.HTTP_204_NO_CONTENT)
