

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class AppsPeopleOzExternalMergedpeopleapiBirthdayBirthdayResolution(enum.StrEnum):
    """
    Only supported for PROFILE/DOMAIN_PROFILE/ACCOUNT container.
    """

    FULL = "FULL"
    MONTH_AND_APPROXIMATED_YEAR = "MONTH_AND_APPROXIMATED_YEAR"
    APPROXIMATED_YEAR = "APPROXIMATED_YEAR"

    def visit(
        self,
        full: typing.Callable[[], T_Result],
        month_and_approximated_year: typing.Callable[[], T_Result],
        approximated_year: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is AppsPeopleOzExternalMergedpeopleapiBirthdayBirthdayResolution.FULL:
            return full()
        if self is AppsPeopleOzExternalMergedpeopleapiBirthdayBirthdayResolution.MONTH_AND_APPROXIMATED_YEAR:
            return month_and_approximated_year()
        if self is AppsPeopleOzExternalMergedpeopleapiBirthdayBirthdayResolution.APPROXIMATED_YEAR:
            return approximated_year()
