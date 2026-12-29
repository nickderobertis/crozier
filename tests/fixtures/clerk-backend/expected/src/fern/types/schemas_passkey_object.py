

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class SchemasPasskeyObject(enum.StrEnum):
    """
    String representing the object's type. Objects of the same type share the same value.
    """

    WEB3WALLET = "web3_wallet"

    def visit(self, web3wallet: typing.Callable[[], T_Result]) -> T_Result:
        if self is SchemasPasskeyObject.WEB3WALLET:
            return web3wallet()
