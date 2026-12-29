

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class KeywordLeaseStatus(enum.StrEnum):
    """
    A lease status. Available values: PENDING, ACTIVE, RELEASED, UNAVAILABLE
    """

    PENDING = "PENDING"
    ACTIVE = "ACTIVE"
    RELEASED = "RELEASED"
    UNAVAILABLE = "UNAVAILABLE"

    def visit(
        self,
        pending: typing.Callable[[], T_Result],
        active: typing.Callable[[], T_Result],
        released: typing.Callable[[], T_Result],
        unavailable: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is KeywordLeaseStatus.PENDING:
            return pending()
        if self is KeywordLeaseStatus.ACTIVE:
            return active()
        if self is KeywordLeaseStatus.RELEASED:
            return released()
        if self is KeywordLeaseStatus.UNAVAILABLE:
            return unavailable()
