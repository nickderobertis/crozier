

import typing

from ...core import enum

T_Result = typing.TypeVar("T_Result")


class SignRequestNormalization(enum.StrEnum):
    RDFC = "RDFC"
    JCS = "JCS"

    def visit(self, rdfc: typing.Callable[[], T_Result], jcs: typing.Callable[[], T_Result]) -> T_Result:
        if self is SignRequestNormalization.RDFC:
            return rdfc()
        if self is SignRequestNormalization.JCS:
            return jcs()
