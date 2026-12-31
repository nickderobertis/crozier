

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class BaseEndpointState(enum.StrEnum):
    NEW = "NEW"
    CONFIRMED = "CONFIRMED"
    INVALID = "INVALID"

    def visit(
        self,
        new: typing.Callable[[], T_Result],
        confirmed: typing.Callable[[], T_Result],
        invalid: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is BaseEndpointState.NEW:
            return new()
        if self is BaseEndpointState.CONFIRMED:
            return confirmed()
        if self is BaseEndpointState.INVALID:
            return invalid()
