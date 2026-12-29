

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class Web3SignatureStatus(enum.StrEnum):
    VERIFIED = "verified"

    def visit(self, verified: typing.Callable[[], T_Result]) -> T_Result:
        if self is Web3SignatureStatus.VERIFIED:
            return verified()
