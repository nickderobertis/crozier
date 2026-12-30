

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class AssistantApiOutputRestrictionsPersonalData(enum.StrEnum):
    """
    The level of personal data which the device can output. See go/personal-readout for detail.
    """

    PERSONAL_DATA_OUTPUT_UNKNOWN = "PERSONAL_DATA_OUTPUT_UNKNOWN"
    ALL_PERSONAL_DATA_WITH_PROACTIVE = "ALL_PERSONAL_DATA_WITH_PROACTIVE"
    ALL_PERSONAL_DATA = "ALL_PERSONAL_DATA"
    NO_PERSONAL_DATA = "NO_PERSONAL_DATA"

    def visit(
        self,
        personal_data_output_unknown: typing.Callable[[], T_Result],
        all_personal_data_with_proactive: typing.Callable[[], T_Result],
        all_personal_data: typing.Callable[[], T_Result],
        no_personal_data: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is AssistantApiOutputRestrictionsPersonalData.PERSONAL_DATA_OUTPUT_UNKNOWN:
            return personal_data_output_unknown()
        if self is AssistantApiOutputRestrictionsPersonalData.ALL_PERSONAL_DATA_WITH_PROACTIVE:
            return all_personal_data_with_proactive()
        if self is AssistantApiOutputRestrictionsPersonalData.ALL_PERSONAL_DATA:
            return all_personal_data()
        if self is AssistantApiOutputRestrictionsPersonalData.NO_PERSONAL_DATA:
            return no_personal_data()
