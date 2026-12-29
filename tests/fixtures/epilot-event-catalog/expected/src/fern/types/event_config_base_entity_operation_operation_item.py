

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class EventConfigBaseEntityOperationOperationItem(enum.StrEnum):
    CREATE_ENTITY = "createEntity"
    UPDATE_ENTITY = "updateEntity"
    DELETE_ENTITY = "deleteEntity"

    def visit(
        self,
        create_entity: typing.Callable[[], T_Result],
        update_entity: typing.Callable[[], T_Result],
        delete_entity: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is EventConfigBaseEntityOperationOperationItem.CREATE_ENTITY:
            return create_entity()
        if self is EventConfigBaseEntityOperationOperationItem.UPDATE_ENTITY:
            return update_entity()
        if self is EventConfigBaseEntityOperationOperationItem.DELETE_ENTITY:
            return delete_entity()
