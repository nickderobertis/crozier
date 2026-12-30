

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class DcpCredentialStatusStatus(enum.StrEnum):
    RECEIVED = "RECEIVED"
    REJECTED = "REJECTED"
    ISSUED = "ISSUED"

    def visit(
        self,
        received: typing.Callable[[], T_Result],
        rejected: typing.Callable[[], T_Result],
        issued: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is DcpCredentialStatusStatus.RECEIVED:
            return received()
        if self is DcpCredentialStatusStatus.REJECTED:
            return rejected()
        if self is DcpCredentialStatusStatus.ISSUED:
            return issued()
