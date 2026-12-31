

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class LogEndStatus(enum.StrEnum):
    """
    How the build ended. `building` is sent only by a stream without `follow=1`, for a deploy that has not left building.
    """

    BUILT = "built"
    FAILED = "failed"
    CANCELED = "canceled"
    BUILDING = "building"

    def visit(
        self,
        built: typing.Callable[[], T_Result],
        failed: typing.Callable[[], T_Result],
        canceled: typing.Callable[[], T_Result],
        building: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is LogEndStatus.BUILT:
            return built()
        if self is LogEndStatus.FAILED:
            return failed()
        if self is LogEndStatus.CANCELED:
            return canceled()
        if self is LogEndStatus.BUILDING:
            return building()
