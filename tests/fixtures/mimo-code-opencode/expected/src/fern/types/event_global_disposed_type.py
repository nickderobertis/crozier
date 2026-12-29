

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class EventGlobalDisposedType(enum.StrEnum):
    GLOBAL_DISPOSED = "global.disposed"

    def visit(self, global_disposed: typing.Callable[[], T_Result]) -> T_Result:
        if self is EventGlobalDisposedType.GLOBAL_DISPOSED:
            return global_disposed()
