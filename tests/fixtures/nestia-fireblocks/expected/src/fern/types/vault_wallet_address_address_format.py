

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class VaultWalletAddressAddressFormat(enum.StrEnum):
    SEGWIT = "SEGWIT"
    LEGACY = "LEGACY"

    def visit(self, segwit: typing.Callable[[], T_Result], legacy: typing.Callable[[], T_Result]) -> T_Result:
        if self is VaultWalletAddressAddressFormat.SEGWIT:
            return segwit()
        if self is VaultWalletAddressAddressFormat.LEGACY:
            return legacy()
