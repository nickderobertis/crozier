

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class CryptocurrencySymbol(enum.StrEnum):
    """
    The cryptocurrency symbol or code ticker options. Assigned by liquidity providers and exchanges.
    """

    BTC = "BTC"
    ETH = "ETH"
    BCH = "BCH"
    LTC = "LTC"
    PYUSD = "PYUSD"
    LINK = "LINK"
    SOL = "SOL"
    MATIC = "MATIC"

    def visit(
        self,
        btc: typing.Callable[[], T_Result],
        eth: typing.Callable[[], T_Result],
        bch: typing.Callable[[], T_Result],
        ltc: typing.Callable[[], T_Result],
        pyusd: typing.Callable[[], T_Result],
        link: typing.Callable[[], T_Result],
        sol: typing.Callable[[], T_Result],
        matic: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is CryptocurrencySymbol.BTC:
            return btc()
        if self is CryptocurrencySymbol.ETH:
            return eth()
        if self is CryptocurrencySymbol.BCH:
            return bch()
        if self is CryptocurrencySymbol.LTC:
            return ltc()
        if self is CryptocurrencySymbol.PYUSD:
            return pyusd()
        if self is CryptocurrencySymbol.LINK:
            return link()
        if self is CryptocurrencySymbol.SOL:
            return sol()
        if self is CryptocurrencySymbol.MATIC:
            return matic()
