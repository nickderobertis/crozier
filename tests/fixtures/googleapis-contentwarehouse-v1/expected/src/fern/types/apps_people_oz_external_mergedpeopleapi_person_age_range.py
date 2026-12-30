

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class AppsPeopleOzExternalMergedpeopleapiPersonAgeRange(enum.StrEnum):
    """
    Deprecated. If age is needed use `person.age_range_repeated` instead. Please see go/people-api-howto:age on how to correctly get age data.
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
        if self is AppsPeopleOzExternalMergedpeopleapiPersonAgeRange.UNKNOWN:
            return unknown()
        if self is AppsPeopleOzExternalMergedpeopleapiPersonAgeRange.LESS_THAN_EIGHTEEN:
            return less_than_eighteen()
        if self is AppsPeopleOzExternalMergedpeopleapiPersonAgeRange.TWENTY_ONE_OR_OLDER:
            return twenty_one_or_older()
        if self is AppsPeopleOzExternalMergedpeopleapiPersonAgeRange.EIGHTEEN_TO_TWENTY:
            return eighteen_to_twenty()
