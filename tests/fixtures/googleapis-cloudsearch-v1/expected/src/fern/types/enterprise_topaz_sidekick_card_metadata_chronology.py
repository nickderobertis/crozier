

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class EnterpriseTopazSidekickCardMetadataChronology(enum.StrEnum):
    """
    Chronology.
    """

    UNKNOWN = "UNKNOWN"
    PAST = "PAST"
    RECENTLY_PAST = "RECENTLY_PAST"
    PRESENT = "PRESENT"
    NEAR_FUTURE = "NEAR_FUTURE"
    FUTURE = "FUTURE"

    def visit(
        self,
        unknown: typing.Callable[[], T_Result],
        past: typing.Callable[[], T_Result],
        recently_past: typing.Callable[[], T_Result],
        present: typing.Callable[[], T_Result],
        near_future: typing.Callable[[], T_Result],
        future: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is EnterpriseTopazSidekickCardMetadataChronology.UNKNOWN:
            return unknown()
        if self is EnterpriseTopazSidekickCardMetadataChronology.PAST:
            return past()
        if self is EnterpriseTopazSidekickCardMetadataChronology.RECENTLY_PAST:
            return recently_past()
        if self is EnterpriseTopazSidekickCardMetadataChronology.PRESENT:
            return present()
        if self is EnterpriseTopazSidekickCardMetadataChronology.NEAR_FUTURE:
            return near_future()
        if self is EnterpriseTopazSidekickCardMetadataChronology.FUTURE:
            return future()
