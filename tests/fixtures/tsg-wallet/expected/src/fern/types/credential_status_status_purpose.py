

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class CredentialStatusStatusPurpose(enum.StrEnum):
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
        if self is CredentialStatusStatusPurpose.REFRESH:
            return refresh()
        if self is CredentialStatusStatusPurpose.REVOCATION:
            return revocation()
        if self is CredentialStatusStatusPurpose.SUSPENSION:
            return suspension()
        if self is CredentialStatusStatusPurpose.MESSAGE:
            return message()
