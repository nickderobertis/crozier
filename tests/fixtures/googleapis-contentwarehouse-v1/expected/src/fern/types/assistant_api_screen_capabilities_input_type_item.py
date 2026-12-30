

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class AssistantApiScreenCapabilitiesInputTypeItem(enum.StrEnum):
    TOUCHSCREEN = "TOUCHSCREEN"

    def visit(self, touchscreen: typing.Callable[[], T_Result]) -> T_Result:
        if self is AssistantApiScreenCapabilitiesInputTypeItem.TOUCHSCREEN:
            return touchscreen()
