

import typing

from ...core import enum

T_Result = typing.TypeVar("T_Result")


class VectorConfigureRequestStatus(enum.StrEnum):
    READY = "ready"
    BUILDING = "building"
    DISABLED = "disabled"
    FAILED = "failed"

    def visit(
        self,
        ready: typing.Callable[[], T_Result],
        building: typing.Callable[[], T_Result],
        disabled: typing.Callable[[], T_Result],
        failed: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is VectorConfigureRequestStatus.READY:
            return ready()
        if self is VectorConfigureRequestStatus.BUILDING:
            return building()
        if self is VectorConfigureRequestStatus.DISABLED:
            return disabled()
        if self is VectorConfigureRequestStatus.FAILED:
            return failed()
