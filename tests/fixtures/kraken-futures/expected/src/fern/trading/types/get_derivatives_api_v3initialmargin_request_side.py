

import typing

from ...core import enum

T_Result = typing.TypeVar("T_Result")


class GetDerivativesApiV3InitialmarginRequestSide(enum.StrEnum):
    BUY = "buy"
    SELL = "sell"

    def visit(self, buy: typing.Callable[[], T_Result], sell: typing.Callable[[], T_Result]) -> T_Result:
        if self is GetDerivativesApiV3InitialmarginRequestSide.BUY:
            return buy()
        if self is GetDerivativesApiV3InitialmarginRequestSide.SELL:
            return sell()
