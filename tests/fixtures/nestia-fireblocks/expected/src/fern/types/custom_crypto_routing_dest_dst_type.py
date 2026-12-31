

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class CustomCryptoRoutingDestDstType(enum.StrEnum):
    """
    The type of destination account the funds are being sent to.
    """

    VAULT = "VAULT"
    EXCHANGE = "EXCHANGE"

    def visit(self, vault: typing.Callable[[], T_Result], exchange: typing.Callable[[], T_Result]) -> T_Result:
        if self is CustomCryptoRoutingDestDstType.VAULT:
            return vault()
        if self is CustomCryptoRoutingDestDstType.EXCHANGE:
            return exchange()
