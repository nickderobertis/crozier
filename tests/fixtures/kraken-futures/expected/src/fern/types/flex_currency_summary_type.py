

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class FlexCurrencySummaryType(enum.StrEnum):
    """
    The type of the account (always multiCollateralMarginAccount).
    """

    MULTI_COLLATERAL_MARGIN_ACCOUNT = "multiCollateralMarginAccount"

    def visit(self, multi_collateral_margin_account: typing.Callable[[], T_Result]) -> T_Result:
        if self is FlexCurrencySummaryType.MULTI_COLLATERAL_MARGIN_ACCOUNT:
            return multi_collateral_margin_account()
