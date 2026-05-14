from typing import Annotated

from fastapi import Depends, Request

from scaffold_app.models.app import AppState


def get_app_state(request: Request) -> AppState:
    return request.state.app_state


AppStateDep = Annotated[AppState, Depends(get_app_state)]
