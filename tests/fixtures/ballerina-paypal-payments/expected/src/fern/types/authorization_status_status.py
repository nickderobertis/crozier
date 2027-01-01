

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class AuthorizationStatusStatus(enum.StrEnum):
    """
    The status for the authorized payment.
    """

    CREATED = "CREATED"
    CAPTURED = "CAPTURED"
    DENIED = "DENIED"
    PARTIALLY_CAPTURED = "PARTIALLY_CAPTURED"
    VOIDED = "VOIDED"
    PENDING = "PENDING"

    def visit(
        self,
        created: typing.Callable[[], T_Result],
        captured: typing.Callable[[], T_Result],
        denied: typing.Callable[[], T_Result],
        partially_captured: typing.Callable[[], T_Result],
        voided: typing.Callable[[], T_Result],
        pending: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is AuthorizationStatusStatus.CREATED:
            return created()
        if self is AuthorizationStatusStatus.CAPTURED:
            return captured()
        if self is AuthorizationStatusStatus.DENIED:
            return denied()
        if self is AuthorizationStatusStatus.PARTIALLY_CAPTURED:
            return partially_captured()
        if self is AuthorizationStatusStatus.VOIDED:
            return voided()
        if self is AuthorizationStatusStatus.PENDING:
            return pending()
