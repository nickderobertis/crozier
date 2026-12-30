

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class AppsPeopleOzExternalMergedpeopleapiAgeRangeTypeAgeOfConsentStatus(enum.StrEnum):
    """
    Deprecated. Use go/supervised-accounts#capabilities-for-child-accounts instead. Denotes whether the user is under the region based Age of Consent. The user's region is based on ClientUserInfo.GlobalTos.AgreedLocation The age is inferred from Birthday field or CertifiedBornBefore field. The region based AoC is specified at go/aoc.
    """

    AOC_STATUS_UNKNOWN = "AOC_STATUS_UNKNOWN"
    UNDER_AOC = "UNDER_AOC"
    AT_OR_ABOVE_AOC = "AT_OR_ABOVE_AOC"

    def visit(
        self,
        aoc_status_unknown: typing.Callable[[], T_Result],
        under_aoc: typing.Callable[[], T_Result],
        at_or_above_aoc: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is AppsPeopleOzExternalMergedpeopleapiAgeRangeTypeAgeOfConsentStatus.AOC_STATUS_UNKNOWN:
            return aoc_status_unknown()
        if self is AppsPeopleOzExternalMergedpeopleapiAgeRangeTypeAgeOfConsentStatus.UNDER_AOC:
            return under_aoc()
        if self is AppsPeopleOzExternalMergedpeopleapiAgeRangeTypeAgeOfConsentStatus.AT_OR_ABOVE_AOC:
            return at_or_above_aoc()
