

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class ComponentStatus(enum.StrEnum):
    QUEUED = "queued"
    BUILDING = "building"
    BUILT = "built"
    FAILED = "failed"
    CANCELED = "canceled"

    def visit(
        self,
        queued: typing.Callable[[], T_Result],
        building: typing.Callable[[], T_Result],
        built: typing.Callable[[], T_Result],
        failed: typing.Callable[[], T_Result],
        canceled: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is ComponentStatus.QUEUED:
            return queued()
        if self is ComponentStatus.BUILDING:
            return building()
        if self is ComponentStatus.BUILT:
            return built()
        if self is ComponentStatus.FAILED:
            return failed()
        if self is ComponentStatus.CANCELED:
            return canceled()
