

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class GeostoreSegmentProtoConstructionStatus(enum.StrEnum):
    CONSTRUCTION_PLANNED = "CONSTRUCTION_PLANNED"
    CONSTRUCTION_STARTED = "CONSTRUCTION_STARTED"
    CONSTRUCTION_COMPLETE = "CONSTRUCTION_COMPLETE"
    CONSTRUCTION_CLOSED_FOR_MAINTENANCE = "CONSTRUCTION_CLOSED_FOR_MAINTENANCE"
    CONSTRUCTION_DISTURBED_BY_MAINTENANCE = "CONSTRUCTION_DISTURBED_BY_MAINTENANCE"

    def visit(
        self,
        construction_planned: typing.Callable[[], T_Result],
        construction_started: typing.Callable[[], T_Result],
        construction_complete: typing.Callable[[], T_Result],
        construction_closed_for_maintenance: typing.Callable[[], T_Result],
        construction_disturbed_by_maintenance: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is GeostoreSegmentProtoConstructionStatus.CONSTRUCTION_PLANNED:
            return construction_planned()
        if self is GeostoreSegmentProtoConstructionStatus.CONSTRUCTION_STARTED:
            return construction_started()
        if self is GeostoreSegmentProtoConstructionStatus.CONSTRUCTION_COMPLETE:
            return construction_complete()
        if self is GeostoreSegmentProtoConstructionStatus.CONSTRUCTION_CLOSED_FOR_MAINTENANCE:
            return construction_closed_for_maintenance()
        if self is GeostoreSegmentProtoConstructionStatus.CONSTRUCTION_DISTURBED_BY_MAINTENANCE:
            return construction_disturbed_by_maintenance()
