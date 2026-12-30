

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class AssistantApiScreenCapabilitiesMaskType(enum.StrEnum):
    UNKNOWN_MASK = "UNKNOWN_MASK"
    NO_MASK = "NO_MASK"
    ROUND_MASK = "ROUND_MASK"

    def visit(
        self,
        unknown_mask: typing.Callable[[], T_Result],
        no_mask: typing.Callable[[], T_Result],
        round_mask: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is AssistantApiScreenCapabilitiesMaskType.UNKNOWN_MASK:
            return unknown_mask()
        if self is AssistantApiScreenCapabilitiesMaskType.NO_MASK:
            return no_mask()
        if self is AssistantApiScreenCapabilitiesMaskType.ROUND_MASK:
            return round_mask()
