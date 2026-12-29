

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class AssistantApiJwnCapabilitiesSupportedCompressionModeItem(enum.StrEnum):
    NONE = "NONE"
    BROTLI = "BROTLI"
    FLATE = "FLATE"

    def visit(
        self,
        none: typing.Callable[[], T_Result],
        brotli: typing.Callable[[], T_Result],
        flate: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is AssistantApiJwnCapabilitiesSupportedCompressionModeItem.NONE:
            return none()
        if self is AssistantApiJwnCapabilitiesSupportedCompressionModeItem.BROTLI:
            return brotli()
        if self is AssistantApiJwnCapabilitiesSupportedCompressionModeItem.FLATE:
            return flate()
