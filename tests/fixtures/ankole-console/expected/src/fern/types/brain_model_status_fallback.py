

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class BrainModelStatusFallback(enum.StrEnum):
    ANKOLE_BROWSER = "ankole_browser"

    def visit(self, ankole_browser: typing.Callable[[], T_Result]) -> T_Result:
        if self is BrainModelStatusFallback.ANKOLE_BROWSER:
            return ankole_browser()
