

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class UserActivityType(enum.StrEnum):
    TRANSFER_FROM = "TRANSFER_FROM"
    TRANSFER_TO = "TRANSFER_TO"
    MINT = "MINT"
    BURN = "BURN"
    MAKE_BID = "MAKE_BID"
    GET_BID = "GET_BID"
    LIST = "LIST"
    BUY = "BUY"
    SELL = "SELL"
    CANCEL_LIST = "CANCEL_LIST"
    CANCEL_BID = "CANCEL_BID"
    AUCTION_BID = "AUCTION_BID"
    AUCTION_CREATED = "AUCTION_CREATED"
    AUCTION_CANCEL = "AUCTION_CANCEL"
    AUCTION_FINISHED = "AUCTION_FINISHED"
    AUCTION_STARTED = "AUCTION_STARTED"
    AUCTION_ENDED = "AUCTION_ENDED"

    def visit(
        self,
        transfer_from: typing.Callable[[], T_Result],
        transfer_to: typing.Callable[[], T_Result],
        mint: typing.Callable[[], T_Result],
        burn: typing.Callable[[], T_Result],
        make_bid: typing.Callable[[], T_Result],
        get_bid: typing.Callable[[], T_Result],
        list_: typing.Callable[[], T_Result],
        buy: typing.Callable[[], T_Result],
        sell: typing.Callable[[], T_Result],
        cancel_list: typing.Callable[[], T_Result],
        cancel_bid: typing.Callable[[], T_Result],
        auction_bid: typing.Callable[[], T_Result],
        auction_created: typing.Callable[[], T_Result],
        auction_cancel: typing.Callable[[], T_Result],
        auction_finished: typing.Callable[[], T_Result],
        auction_started: typing.Callable[[], T_Result],
        auction_ended: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is UserActivityType.TRANSFER_FROM:
            return transfer_from()
        if self is UserActivityType.TRANSFER_TO:
            return transfer_to()
        if self is UserActivityType.MINT:
            return mint()
        if self is UserActivityType.BURN:
            return burn()
        if self is UserActivityType.MAKE_BID:
            return make_bid()
        if self is UserActivityType.GET_BID:
            return get_bid()
        if self is UserActivityType.LIST:
            return list_()
        if self is UserActivityType.BUY:
            return buy()
        if self is UserActivityType.SELL:
            return sell()
        if self is UserActivityType.CANCEL_LIST:
            return cancel_list()
        if self is UserActivityType.CANCEL_BID:
            return cancel_bid()
        if self is UserActivityType.AUCTION_BID:
            return auction_bid()
        if self is UserActivityType.AUCTION_CREATED:
            return auction_created()
        if self is UserActivityType.AUCTION_CANCEL:
            return auction_cancel()
        if self is UserActivityType.AUCTION_FINISHED:
            return auction_finished()
        if self is UserActivityType.AUCTION_STARTED:
            return auction_started()
        if self is UserActivityType.AUCTION_ENDED:
            return auction_ended()
