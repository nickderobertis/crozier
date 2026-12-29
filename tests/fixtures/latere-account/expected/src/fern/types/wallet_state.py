

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class WalletState(enum.StrEnum):
    """
    `Open` while the wallet has credit, `Exhausted` once it has spent it. Empty when the wallet cannot be read at the gateway now.
    """

    OPEN = "Open"
    EXHAUSTED = "Exhausted"

    def visit(self, open: typing.Callable[[], T_Result], exhausted: typing.Callable[[], T_Result]) -> T_Result:
        if self is WalletState.OPEN:
            return open()
        if self is WalletState.EXHAUSTED:
            return exhausted()
