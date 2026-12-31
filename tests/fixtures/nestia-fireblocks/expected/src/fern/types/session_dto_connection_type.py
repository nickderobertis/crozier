

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class SessionDtoConnectionType(enum.StrEnum):
    """
    The connection's type
    """

    WALLET_CONNECT = "WalletConnect"

    def visit(self, wallet_connect: typing.Callable[[], T_Result]) -> T_Result:
        if self is SessionDtoConnectionType.WALLET_CONNECT:
            return wallet_connect()
