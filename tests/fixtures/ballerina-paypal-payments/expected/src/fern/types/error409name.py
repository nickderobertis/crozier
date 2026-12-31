

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class Error409Name(enum.StrEnum):
    RESOURCE_CONFLICT = "RESOURCE_CONFLICT"

    def visit(self, resource_conflict: typing.Callable[[], T_Result]) -> T_Result:
        if self is Error409Name.RESOURCE_CONFLICT:
            return resource_conflict()
