

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class ContextSourceRequestSourceKeyColumn(enum.StrEnum):
    ID = "id"

    def visit(self, id: typing.Callable[[], T_Result]) -> T_Result:
        if self is ContextSourceRequestSourceKeyColumn.ID:
            return id()
