

import typing

from ...core import enum

T_Result = typing.TypeVar("T_Result")


class GetRatesRequestType(enum.StrEnum):
    INDICATIVE = "indicative"
    FIRM = "firm"

    def visit(self, indicative: typing.Callable[[], T_Result], firm: typing.Callable[[], T_Result]) -> T_Result:
        if self is GetRatesRequestType.INDICATIVE:
            return indicative()
        if self is GetRatesRequestType.FIRM:
            return firm()
