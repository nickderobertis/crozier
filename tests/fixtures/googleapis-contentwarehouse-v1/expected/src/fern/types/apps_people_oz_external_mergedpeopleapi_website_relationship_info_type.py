

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class AppsPeopleOzExternalMergedpeopleapiWebsiteRelationshipInfoType(enum.StrEnum):
    UNKNOWN = "UNKNOWN"
    ME = "ME"
    NOT_ME = "NOT_ME"
    CONTRIBUTOR_TO = "CONTRIBUTOR_TO"
    PAST_CONTRIBUTOR_TO = "PAST_CONTRIBUTOR_TO"

    def visit(
        self,
        unknown: typing.Callable[[], T_Result],
        me: typing.Callable[[], T_Result],
        not_me: typing.Callable[[], T_Result],
        contributor_to: typing.Callable[[], T_Result],
        past_contributor_to: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is AppsPeopleOzExternalMergedpeopleapiWebsiteRelationshipInfoType.UNKNOWN:
            return unknown()
        if self is AppsPeopleOzExternalMergedpeopleapiWebsiteRelationshipInfoType.ME:
            return me()
        if self is AppsPeopleOzExternalMergedpeopleapiWebsiteRelationshipInfoType.NOT_ME:
            return not_me()
        if self is AppsPeopleOzExternalMergedpeopleapiWebsiteRelationshipInfoType.CONTRIBUTOR_TO:
            return contributor_to()
        if self is AppsPeopleOzExternalMergedpeopleapiWebsiteRelationshipInfoType.PAST_CONTRIBUTOR_TO:
            return past_contributor_to()
