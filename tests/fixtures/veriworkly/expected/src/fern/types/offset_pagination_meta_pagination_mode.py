

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class OffsetPaginationMetaPaginationMode(enum.StrEnum):
    OFFSET = "offset"

    def visit(self, offset: typing.Callable[[], T_Result]) -> T_Result:
        if self is OffsetPaginationMetaPaginationMode.OFFSET:
            return offset()
