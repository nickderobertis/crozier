

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class StatusResultIntegrityGradeBasis(enum.StrEnum):
    CALLER_CAN_WRITE = "caller_can_write"
    CALLER_CANNOT_WRITE = "caller_cannot_write"
    ACCESS_NOT_ESTABLISHED = "access_not_established"

    def visit(
        self,
        caller_can_write: typing.Callable[[], T_Result],
        caller_cannot_write: typing.Callable[[], T_Result],
        access_not_established: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is StatusResultIntegrityGradeBasis.CALLER_CAN_WRITE:
            return caller_can_write()
        if self is StatusResultIntegrityGradeBasis.CALLER_CANNOT_WRITE:
            return caller_cannot_write()
        if self is StatusResultIntegrityGradeBasis.ACCESS_NOT_ESTABLISHED:
            return access_not_established()
