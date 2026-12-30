

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class AppsPeopleOzExternalMergedpeopleapiContactGroupMembershipSystemContactGroupId(enum.StrEnum):
    """
    This field will be populated when the membership is in a system-reserved contact-group.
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
        if self is AppsPeopleOzExternalMergedpeopleapiContactGroupMembershipSystemContactGroupId.UNKNOWN:
            return unknown()
        if self is AppsPeopleOzExternalMergedpeopleapiContactGroupMembershipSystemContactGroupId.MY_CONTACTS:
            return my_contacts()
        if self is AppsPeopleOzExternalMergedpeopleapiContactGroupMembershipSystemContactGroupId.STARRED:
            return starred()
        if self is AppsPeopleOzExternalMergedpeopleapiContactGroupMembershipSystemContactGroupId.FRIENDS:
            return friends()
        if self is AppsPeopleOzExternalMergedpeopleapiContactGroupMembershipSystemContactGroupId.FAMILY:
            return family()
        if self is AppsPeopleOzExternalMergedpeopleapiContactGroupMembershipSystemContactGroupId.COWORKERS:
            return coworkers()
