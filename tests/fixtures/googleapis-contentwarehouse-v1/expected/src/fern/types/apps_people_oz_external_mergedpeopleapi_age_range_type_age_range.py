

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class AppsPeopleOzExternalMergedpeopleapiAgeRangeTypeAgeRange(enum.StrEnum):
    """
    Deprecated. Please read go/people-api-howto:age on how to get age data. Age range is populated based on `account_birthday` and `certified_born_before`, which may not be set for dasher users.
    """

    UNKNOWN = "UNKNOWN"
    LESS_THAN_EIGHTEEN = "LESS_THAN_EIGHTEEN"
    TWENTY_ONE_OR_OLDER = "TWENTY_ONE_OR_OLDER"
    EIGHTEEN_TO_TWENTY = "EIGHTEEN_TO_TWENTY"

    def visit(
        self,
        unknown: typing.Callable[[], T_Result],
        less_than_eighteen: typing.Callable[[], T_Result],
        twenty_one_or_older: typing.Callable[[], T_Result],
        eighteen_to_twenty: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is AppsPeopleOzExternalMergedpeopleapiAgeRangeTypeAgeRange.UNKNOWN:
            return unknown()
        if self is AppsPeopleOzExternalMergedpeopleapiAgeRangeTypeAgeRange.LESS_THAN_EIGHTEEN:
            return less_than_eighteen()
        if self is AppsPeopleOzExternalMergedpeopleapiAgeRangeTypeAgeRange.TWENTY_ONE_OR_OLDER:
            return twenty_one_or_older()
        if self is AppsPeopleOzExternalMergedpeopleapiAgeRangeTypeAgeRange.EIGHTEEN_TO_TWENTY:
            return eighteen_to_twenty()
