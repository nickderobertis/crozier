

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class EventTodoUpdatedType(enum.StrEnum):
    TODO_UPDATED = "todo.updated"

    def visit(self, todo_updated: typing.Callable[[], T_Result]) -> T_Result:
        if self is EventTodoUpdatedType.TODO_UPDATED:
            return todo_updated()
