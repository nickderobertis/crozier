

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class VerifiedCredentialStatusStatusPurpose(enum.StrEnum):
    REFRESH = "refresh"
    REVOCATION = "revocation"
    SUSPENSION = "suspension"
    MESSAGE = "message"

    def visit(
        self,
        refresh: typing.Callable[[], T_Result],
        revocation: typing.Callable[[], T_Result],
        suspension: typing.Callable[[], T_Result],
        message: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is VerifiedCredentialStatusStatusPurpose.REFRESH:
            return refresh()
        if self is VerifiedCredentialStatusStatusPurpose.REVOCATION:
            return revocation()
        if self is VerifiedCredentialStatusStatusPurpose.SUSPENSION:
            return suspension()
        if self is VerifiedCredentialStatusStatusPurpose.MESSAGE:
            return message()
