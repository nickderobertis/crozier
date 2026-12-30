

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class AssistantApiSettingsHospitalityCardSettingsCardConfigModuleId(enum.StrEnum):
    """
    Module ID.
    """

    UNKNOWN = "UNKNOWN"
    MID_STAY_SURVEY = "MID_STAY_SURVEY"
    CHECK_OUT = "CHECK_OUT"
    CHECK_IN = "CHECK_IN"
    RESET = "RESET"

    def visit(
        self,
        unknown: typing.Callable[[], T_Result],
        mid_stay_survey: typing.Callable[[], T_Result],
        check_out: typing.Callable[[], T_Result],
        check_in: typing.Callable[[], T_Result],
        reset: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is AssistantApiSettingsHospitalityCardSettingsCardConfigModuleId.UNKNOWN:
            return unknown()
        if self is AssistantApiSettingsHospitalityCardSettingsCardConfigModuleId.MID_STAY_SURVEY:
            return mid_stay_survey()
        if self is AssistantApiSettingsHospitalityCardSettingsCardConfigModuleId.CHECK_OUT:
            return check_out()
        if self is AssistantApiSettingsHospitalityCardSettingsCardConfigModuleId.CHECK_IN:
            return check_in()
        if self is AssistantApiSettingsHospitalityCardSettingsCardConfigModuleId.RESET:
            return reset()
