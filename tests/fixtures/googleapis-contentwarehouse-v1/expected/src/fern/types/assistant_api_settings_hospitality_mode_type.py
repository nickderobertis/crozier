

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class AssistantApiSettingsHospitalityModeType(enum.StrEnum):
    UNKNOWN_TYPE = "UNKNOWN_TYPE"
    HOTEL_ROOM = "HOTEL_ROOM"
    INTERPRETER = "INTERPRETER"
    SENIOR_LIVING_ROOM = "SENIOR_LIVING_ROOM"
    RETAIL_DEMO = "RETAIL_DEMO"

    def visit(
        self,
        unknown_type: typing.Callable[[], T_Result],
        hotel_room: typing.Callable[[], T_Result],
        interpreter: typing.Callable[[], T_Result],
        senior_living_room: typing.Callable[[], T_Result],
        retail_demo: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is AssistantApiSettingsHospitalityModeType.UNKNOWN_TYPE:
            return unknown_type()
        if self is AssistantApiSettingsHospitalityModeType.HOTEL_ROOM:
            return hotel_room()
        if self is AssistantApiSettingsHospitalityModeType.INTERPRETER:
            return interpreter()
        if self is AssistantApiSettingsHospitalityModeType.SENIOR_LIVING_ROOM:
            return senior_living_room()
        if self is AssistantApiSettingsHospitalityModeType.RETAIL_DEMO:
            return retail_demo()
