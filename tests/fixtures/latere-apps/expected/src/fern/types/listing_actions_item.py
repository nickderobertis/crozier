

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class ListingActionsItem(enum.StrEnum):
    ASK = "ask"
    CHANGE = "change"
    ASK_AGAIN = "ask_again"
    WITHDRAW = "withdraw"

    def visit(
        self,
        ask: typing.Callable[[], T_Result],
        change: typing.Callable[[], T_Result],
        ask_again: typing.Callable[[], T_Result],
        withdraw: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is ListingActionsItem.ASK:
            return ask()
        if self is ListingActionsItem.CHANGE:
            return change()
        if self is ListingActionsItem.ASK_AGAIN:
            return ask_again()
        if self is ListingActionsItem.WITHDRAW:
            return withdraw()
