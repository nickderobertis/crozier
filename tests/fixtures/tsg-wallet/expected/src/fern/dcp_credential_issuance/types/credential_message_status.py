

import typing

from ...core import enum

T_Result = typing.TypeVar("T_Result")


class CredentialMessageStatus(enum.StrEnum):
    ISSUED = "ISSUED"
    REJECTED = "REJECTED"

    def visit(self, issued: typing.Callable[[], T_Result], rejected: typing.Callable[[], T_Result]) -> T_Result:
        if self is CredentialMessageStatus.ISSUED:
            return issued()
        if self is CredentialMessageStatus.REJECTED:
            return rejected()
