

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class ForecastSkippingWhy(enum.StrEnum):
    """
    Its weekly allowance is reached, or the proactive pool is spent.
    """

    ALLOWANCE = "allowance"
    SHARE = "share"

    def visit(self, allowance: typing.Callable[[], T_Result], share: typing.Callable[[], T_Result]) -> T_Result:
        if self is ForecastSkippingWhy.ALLOWANCE:
            return allowance()
        if self is ForecastSkippingWhy.SHARE:
            return share()
