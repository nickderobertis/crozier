

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class CaCsrKeyAlgo(enum.StrEnum):
    RSA = "rsa"
    ECDSA = "ecdsa"

    def visit(self, rsa: typing.Callable[[], T_Result], ecdsa: typing.Callable[[], T_Result]) -> T_Result:
        if self is CaCsrKeyAlgo.RSA:
            return rsa()
        if self is CaCsrKeyAlgo.ECDSA:
            return ecdsa()
