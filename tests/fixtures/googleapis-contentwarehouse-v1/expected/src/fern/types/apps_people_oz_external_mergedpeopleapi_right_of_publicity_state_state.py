

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class AppsPeopleOzExternalMergedpeopleapiRightOfPublicityStateState(enum.StrEnum):
    STATE_UNSPECIFIED = "STATE_UNSPECIFIED"
    NOT_OK_TO_DISPLAY = "NOT_OK_TO_DISPLAY"
    OK_TO_DISPLAY = "OK_TO_DISPLAY"
    OK_TO_DISPLAY_IN_NON_ADS_COMMERCIAL_CONTEXT = "OK_TO_DISPLAY_IN_NON_ADS_COMMERCIAL_CONTEXT"

    def visit(
        self,
        state_unspecified: typing.Callable[[], T_Result],
        not_ok_to_display: typing.Callable[[], T_Result],
        ok_to_display: typing.Callable[[], T_Result],
        ok_to_display_in_non_ads_commercial_context: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is AppsPeopleOzExternalMergedpeopleapiRightOfPublicityStateState.STATE_UNSPECIFIED:
            return state_unspecified()
        if self is AppsPeopleOzExternalMergedpeopleapiRightOfPublicityStateState.NOT_OK_TO_DISPLAY:
            return not_ok_to_display()
        if self is AppsPeopleOzExternalMergedpeopleapiRightOfPublicityStateState.OK_TO_DISPLAY:
            return ok_to_display()
        if (
            self
            is AppsPeopleOzExternalMergedpeopleapiRightOfPublicityStateState.OK_TO_DISPLAY_IN_NON_ADS_COMMERCIAL_CONTEXT
        ):
            return ok_to_display_in_non_ads_commercial_context()
