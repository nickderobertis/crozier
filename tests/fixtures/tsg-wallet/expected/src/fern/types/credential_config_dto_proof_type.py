

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class CredentialConfigDtoProofType(enum.StrEnum):
    """
    Type of proof used for the credential
    """

    LDP = "ldp"
    JWT = "jwt"

    def visit(self, ldp: typing.Callable[[], T_Result], jwt: typing.Callable[[], T_Result]) -> T_Result:
        if self is CredentialConfigDtoProofType.LDP:
            return ldp()
        if self is CredentialConfigDtoProofType.JWT:
            return jwt()
