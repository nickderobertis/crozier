

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class AppsPeopleOzExternalMergedpeopleapiRosterMemberMemberType(enum.StrEnum):
    """
    Type of the member.
    """

    ROSTER_MEMBER_TYPE_UNSPECIFIED = "ROSTER_MEMBER_TYPE_UNSPECIFIED"
    PERSON = "PERSON"
    ROSTER = "ROSTER"

    def visit(
        self,
        roster_member_type_unspecified: typing.Callable[[], T_Result],
        person: typing.Callable[[], T_Result],
        roster: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is AppsPeopleOzExternalMergedpeopleapiRosterMemberMemberType.ROSTER_MEMBER_TYPE_UNSPECIFIED:
            return roster_member_type_unspecified()
        if self is AppsPeopleOzExternalMergedpeopleapiRosterMemberMemberType.PERSON:
            return person()
        if self is AppsPeopleOzExternalMergedpeopleapiRosterMemberMemberType.ROSTER:
            return roster()
