

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class NumberLeaseStatus(enum.StrEnum):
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
        if self is NumberLeaseStatus.PENDING:
            return pending()
        if self is NumberLeaseStatus.ACTIVE:
            return active()
        if self is NumberLeaseStatus.RELEASED:
            return released()
        if self is NumberLeaseStatus.UNAVAILABLE:
            return unavailable()
