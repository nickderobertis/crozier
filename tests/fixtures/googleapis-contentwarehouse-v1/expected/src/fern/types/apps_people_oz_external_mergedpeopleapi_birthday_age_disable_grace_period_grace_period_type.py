

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class AppsPeopleOzExternalMergedpeopleapiBirthdayAgeDisableGracePeriodGracePeriodType(enum.StrEnum):
    UNKNOWN = "UNKNOWN"
    USER_SPECIFIED_BIRTHDAY = "USER_SPECIFIED_BIRTHDAY"
    UNDERAGE_SUSPECTED = "UNDERAGE_SUSPECTED"

    def visit(
        self,
        unknown: typing.Callable[[], T_Result],
        user_specified_birthday: typing.Callable[[], T_Result],
        underage_suspected: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is AppsPeopleOzExternalMergedpeopleapiBirthdayAgeDisableGracePeriodGracePeriodType.UNKNOWN:
            return unknown()
        if (
            self
            is AppsPeopleOzExternalMergedpeopleapiBirthdayAgeDisableGracePeriodGracePeriodType.USER_SPECIFIED_BIRTHDAY
        ):
            return user_specified_birthday()
        if self is AppsPeopleOzExternalMergedpeopleapiBirthdayAgeDisableGracePeriodGracePeriodType.UNDERAGE_SUSPECTED:
            return underage_suspected()
