

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class AppsPeopleOzExternalMergedpeopleapiFieldAclAuthorizedViewersItem(enum.StrEnum):
    AUTHORIZED_VIEWER_UNSPECIFIED = "AUTHORIZED_VIEWER_UNSPECIFIED"
    IDENTITY_ACL_ESTABLISHED = "IDENTITY_ACL_ESTABLISHED"
    SAME_ORGANIZATION = "SAME_ORGANIZATION"
    SAME_UNICORN_FAMILY = "SAME_UNICORN_FAMILY"
    ALL_USERS = "ALL_USERS"

    def visit(
        self,
        authorized_viewer_unspecified: typing.Callable[[], T_Result],
        identity_acl_established: typing.Callable[[], T_Result],
        same_organization: typing.Callable[[], T_Result],
        same_unicorn_family: typing.Callable[[], T_Result],
        all_users: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is AppsPeopleOzExternalMergedpeopleapiFieldAclAuthorizedViewersItem.AUTHORIZED_VIEWER_UNSPECIFIED:
            return authorized_viewer_unspecified()
        if self is AppsPeopleOzExternalMergedpeopleapiFieldAclAuthorizedViewersItem.IDENTITY_ACL_ESTABLISHED:
            return identity_acl_established()
        if self is AppsPeopleOzExternalMergedpeopleapiFieldAclAuthorizedViewersItem.SAME_ORGANIZATION:
            return same_organization()
        if self is AppsPeopleOzExternalMergedpeopleapiFieldAclAuthorizedViewersItem.SAME_UNICORN_FAMILY:
            return same_unicorn_family()
        if self is AppsPeopleOzExternalMergedpeopleapiFieldAclAuthorizedViewersItem.ALL_USERS:
            return all_users()
