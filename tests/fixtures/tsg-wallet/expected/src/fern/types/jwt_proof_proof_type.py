

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class JwtProofProofType(enum.StrEnum):
    JWT = "jwt"
    DI_VP = "di_vp"
    ATTESTATION = "attestation"

    def visit(
        self,
        jwt: typing.Callable[[], T_Result],
        di_vp: typing.Callable[[], T_Result],
        attestation: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is JwtProofProofType.JWT:
            return jwt()
        if self is JwtProofProofType.DI_VP:
            return di_vp()
        if self is JwtProofProofType.ATTESTATION:
            return attestation()
