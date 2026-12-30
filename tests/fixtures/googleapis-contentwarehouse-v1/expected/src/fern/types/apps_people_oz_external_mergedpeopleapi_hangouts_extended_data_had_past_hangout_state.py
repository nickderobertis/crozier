

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class AppsPeopleOzExternalMergedpeopleapiHangoutsExtendedDataHadPastHangoutState(enum.StrEnum):
    UNKNOWN_PAST_HANGOUT_STATE = "UNKNOWN_PAST_HANGOUT_STATE"
    HAD_PAST_HANGOUT = "HAD_PAST_HANGOUT"
    NO_PAST_HANGOUT = "NO_PAST_HANGOUT"

    def visit(
        self,
        unknown_past_hangout_state: typing.Callable[[], T_Result],
        had_past_hangout: typing.Callable[[], T_Result],
        no_past_hangout: typing.Callable[[], T_Result],
    ) -> T_Result:
        if (
            self
            is AppsPeopleOzExternalMergedpeopleapiHangoutsExtendedDataHadPastHangoutState.UNKNOWN_PAST_HANGOUT_STATE
        ):
            return unknown_past_hangout_state()
        if self is AppsPeopleOzExternalMergedpeopleapiHangoutsExtendedDataHadPastHangoutState.HAD_PAST_HANGOUT:
            return had_past_hangout()
        if self is AppsPeopleOzExternalMergedpeopleapiHangoutsExtendedDataHadPastHangoutState.NO_PAST_HANGOUT:
            return no_past_hangout()
