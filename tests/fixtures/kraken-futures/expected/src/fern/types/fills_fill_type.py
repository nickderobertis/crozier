

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class FillsFillType(enum.StrEnum):
    """
    The classification of the fill.
    """

    MAKER = "maker"
    TAKER = "taker"
    LIQUIDATION = "liquidation"
    ASSIGNOR = "assignor"
    ASSIGNEE = "assignee"
    TAKER_AFTER_EDIT = "takerAfterEdit"
    UNWIND_BANKRUPT = "unwindBankrupt"
    UNWIND_COUNTERPARTY = "unwindCounterparty"

    def visit(
        self,
        maker: typing.Callable[[], T_Result],
        taker: typing.Callable[[], T_Result],
        liquidation: typing.Callable[[], T_Result],
        assignor: typing.Callable[[], T_Result],
        assignee: typing.Callable[[], T_Result],
        taker_after_edit: typing.Callable[[], T_Result],
        unwind_bankrupt: typing.Callable[[], T_Result],
        unwind_counterparty: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is FillsFillType.MAKER:
            return maker()
        if self is FillsFillType.TAKER:
            return taker()
        if self is FillsFillType.LIQUIDATION:
            return liquidation()
        if self is FillsFillType.ASSIGNOR:
            return assignor()
        if self is FillsFillType.ASSIGNEE:
            return assignee()
        if self is FillsFillType.TAKER_AFTER_EDIT:
            return taker_after_edit()
        if self is FillsFillType.UNWIND_BANKRUPT:
            return unwind_bankrupt()
        if self is FillsFillType.UNWIND_COUNTERPARTY:
            return unwind_counterparty()
