

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class CustomEventEventType(enum.StrEnum):
    """
    The type of this Event
    """

    CUSTOM = "custom"

    def visit(self, custom: typing.Callable[[], T_Result]) -> T_Result:
        if self is CustomEventEventType.CUSTOM:
            return custom()
