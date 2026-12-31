

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class ActionType(enum.StrEnum):
    ADD_KEY = "ADD_KEY"
    ADD_SERVICE = "ADD_SERVICE"
    PATCH_CONTEXT = "PATCH_CONTEXT"
    REMOVE_KEY = "REMOVE_KEY"
    REMOVE_SERVICE = "REMOVE_SERVICE"
    UPDATE_SERVICE = "UPDATE_SERVICE"

    def visit(
        self,
        add_key: typing.Callable[[], T_Result],
        add_service: typing.Callable[[], T_Result],
        patch_context: typing.Callable[[], T_Result],
        remove_key: typing.Callable[[], T_Result],
        remove_service: typing.Callable[[], T_Result],
        update_service: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is ActionType.ADD_KEY:
            return add_key()
        if self is ActionType.ADD_SERVICE:
            return add_service()
        if self is ActionType.PATCH_CONTEXT:
            return patch_context()
        if self is ActionType.REMOVE_KEY:
            return remove_key()
        if self is ActionType.REMOVE_SERVICE:
            return remove_service()
        if self is ActionType.UPDATE_SERVICE:
            return update_service()
