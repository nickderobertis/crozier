

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class AppsPeopleOzExternalMergedpeopleapiMembershipSystemContactGroupId(enum.StrEnum):
    """
    The membership has a contact_group_id, this field will be populated when the membership is in a system-reserved contact-group.
    """

    UNKNOWN = "UNKNOWN"
    MY_CONTACTS = "MY_CONTACTS"
    STARRED = "STARRED"
    FRIENDS = "FRIENDS"
    FAMILY = "FAMILY"
    COWORKERS = "COWORKERS"

    def visit(
        self,
        unknown: typing.Callable[[], T_Result],
        my_contacts: typing.Callable[[], T_Result],
        starred: typing.Callable[[], T_Result],
        friends: typing.Callable[[], T_Result],
        family: typing.Callable[[], T_Result],
        coworkers: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is AppsPeopleOzExternalMergedpeopleapiMembershipSystemContactGroupId.UNKNOWN:
            return unknown()
        if self is AppsPeopleOzExternalMergedpeopleapiMembershipSystemContactGroupId.MY_CONTACTS:
            return my_contacts()
        if self is AppsPeopleOzExternalMergedpeopleapiMembershipSystemContactGroupId.STARRED:
            return starred()
        if self is AppsPeopleOzExternalMergedpeopleapiMembershipSystemContactGroupId.FRIENDS:
            return friends()
        if self is AppsPeopleOzExternalMergedpeopleapiMembershipSystemContactGroupId.FAMILY:
            return family()
        if self is AppsPeopleOzExternalMergedpeopleapiMembershipSystemContactGroupId.COWORKERS:
            return coworkers()
