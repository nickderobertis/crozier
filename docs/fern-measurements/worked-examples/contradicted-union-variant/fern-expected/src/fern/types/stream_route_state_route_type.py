

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class StreamRouteStateRouteType(enum.StrEnum):
    STREAM = "STREAM"

    def visit(self, stream: typing.Callable[[], T_Result]) -> T_Result:
        if self is StreamRouteStateRouteType.STREAM:
            return stream()
