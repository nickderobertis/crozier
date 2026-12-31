

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class TradingAccountType(enum.StrEnum):
    COIN_FUTURES = "COIN_FUTURES"
    COIN_MARGINED_SWAP = "COIN_MARGINED_SWAP"
    EXCHANGE = "EXCHANGE"
    FUNDING = "FUNDING"
    FUNDABLE = "FUNDABLE"
    FUTURES = "FUTURES"
    FUTURES_CROSS = "FUTURES_CROSS"
    MARGIN = "MARGIN"
    MARGIN_CROSS = "MARGIN_CROSS"
    OPTIONS = "OPTIONS"
    SPOT = "SPOT"
    USDT_MARGINED_SWAP_CROSS = "USDT_MARGINED_SWAP_CROSS"
    USDT_FUTURES = "USDT_FUTURES"
    UNIFIED = "UNIFIED"

    def visit(
        self,
        coin_futures: typing.Callable[[], T_Result],
        coin_margined_swap: typing.Callable[[], T_Result],
        exchange: typing.Callable[[], T_Result],
        funding: typing.Callable[[], T_Result],
        fundable: typing.Callable[[], T_Result],
        futures: typing.Callable[[], T_Result],
        futures_cross: typing.Callable[[], T_Result],
        margin: typing.Callable[[], T_Result],
        margin_cross: typing.Callable[[], T_Result],
        options: typing.Callable[[], T_Result],
        spot: typing.Callable[[], T_Result],
        usdt_margined_swap_cross: typing.Callable[[], T_Result],
        usdt_futures: typing.Callable[[], T_Result],
        unified: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is TradingAccountType.COIN_FUTURES:
            return coin_futures()
        if self is TradingAccountType.COIN_MARGINED_SWAP:
            return coin_margined_swap()
        if self is TradingAccountType.EXCHANGE:
            return exchange()
        if self is TradingAccountType.FUNDING:
            return funding()
        if self is TradingAccountType.FUNDABLE:
            return fundable()
        if self is TradingAccountType.FUTURES:
            return futures()
        if self is TradingAccountType.FUTURES_CROSS:
            return futures_cross()
        if self is TradingAccountType.MARGIN:
            return margin()
        if self is TradingAccountType.MARGIN_CROSS:
            return margin_cross()
        if self is TradingAccountType.OPTIONS:
            return options()
        if self is TradingAccountType.SPOT:
            return spot()
        if self is TradingAccountType.USDT_MARGINED_SWAP_CROSS:
            return usdt_margined_swap_cross()
        if self is TradingAccountType.USDT_FUTURES:
            return usdt_futures()
        if self is TradingAccountType.UNIFIED:
            return unified()
