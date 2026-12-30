

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class AssistantApiSuggestionsSupportEscapeHatchSupported(enum.StrEnum):
    """
    Whether client supports escape hatches aka post execution suggestions go/nga-escape-hatch-prd
    """

    UNSUPPORTED = "UNSUPPORTED"
    NGA_ESCAPE_HATCH = "NGA_ESCAPE_HATCH"

    def visit(
        self, unsupported: typing.Callable[[], T_Result], nga_escape_hatch: typing.Callable[[], T_Result]
    ) -> T_Result:
        if self is AssistantApiSuggestionsSupportEscapeHatchSupported.UNSUPPORTED:
            return unsupported()
        if self is AssistantApiSuggestionsSupportEscapeHatchSupported.NGA_ESCAPE_HATCH:
            return nga_escape_hatch()
