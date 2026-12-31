

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class Network(enum.StrEnum):
    SOL = "sol"
    ETH = "eth"
    BITCOIN = "bitcoin"
    USDC = "usdc"

    def visit(
        self,
        sol: typing.Callable[[], T_Result],
        eth: typing.Callable[[], T_Result],
        bitcoin: typing.Callable[[], T_Result],
        usdc: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is Network.SOL:
            return sol()
        if self is Network.ETH:
            return eth()
        if self is Network.BITCOIN:
            return bitcoin()
        if self is Network.USDC:
            return usdc()
