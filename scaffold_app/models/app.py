from pydantic import BaseModel, ConfigDict

from scaffold_app.models.item import Item


class AppState(BaseModel):
    model_config = ConfigDict(arbitrary_types_allowed=True)

    # Demo scaffold only: use an in-memory dict instead of persistence.
    items: dict[str, Item] = {}
