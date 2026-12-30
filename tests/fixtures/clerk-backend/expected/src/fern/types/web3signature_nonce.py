

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class Web3SignatureNonce(enum.StrEnum):
    NONCE = "nonce"

    def visit(self, nonce: typing.Callable[[], T_Result]) -> T_Result:
        if self is Web3SignatureNonce.NONCE:
            return nonce()
