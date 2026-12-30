

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class AssistantVerticalsHomeautomationProtoCommonStructureBasedRoutineType(enum.StrEnum):
    UNDEFINED = "UNDEFINED"
    CURATED = "CURATED"
    ALARM = "ALARM"
    CUSTOM = "CUSTOM"

    def visit(
        self,
        undefined: typing.Callable[[], T_Result],
        curated: typing.Callable[[], T_Result],
        alarm: typing.Callable[[], T_Result],
        custom: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is AssistantVerticalsHomeautomationProtoCommonStructureBasedRoutineType.UNDEFINED:
            return undefined()
        if self is AssistantVerticalsHomeautomationProtoCommonStructureBasedRoutineType.CURATED:
            return curated()
        if self is AssistantVerticalsHomeautomationProtoCommonStructureBasedRoutineType.ALARM:
            return alarm()
        if self is AssistantVerticalsHomeautomationProtoCommonStructureBasedRoutineType.CUSTOM:
            return custom()
