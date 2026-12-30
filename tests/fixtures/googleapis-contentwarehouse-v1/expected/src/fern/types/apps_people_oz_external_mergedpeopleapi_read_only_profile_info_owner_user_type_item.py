

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class AppsPeopleOzExternalMergedpeopleapiReadOnlyProfileInfoOwnerUserTypeItem(enum.StrEnum):
    OWNER_USER_TYPE_UNKNOWN = "OWNER_USER_TYPE_UNKNOWN"
    GOOGLE_USER = "GOOGLE_USER"
    GPLUS_USER = "GPLUS_USER"
    GPLUS_DISABLED_BY_ADMIN = "GPLUS_DISABLED_BY_ADMIN"
    GOOGLE_APPS_USER = "GOOGLE_APPS_USER"
    GOOGLE_APPS_SELF_MANAGED_USER = "GOOGLE_APPS_SELF_MANAGED_USER"
    GOOGLE_FAMILY_USER = "GOOGLE_FAMILY_USER"
    GOOGLE_FAMILY_CHILD_USER = "GOOGLE_FAMILY_CHILD_USER"
    GOOGLE_APPS_ADMIN_DISABLED = "GOOGLE_APPS_ADMIN_DISABLED"
    GOOGLE_ONE_USER = "GOOGLE_ONE_USER"
    GOOGLE_FAMILY_CONVERTED_CHILD_USER = "GOOGLE_FAMILY_CONVERTED_CHILD_USER"

    def visit(
        self,
        owner_user_type_unknown: typing.Callable[[], T_Result],
        google_user: typing.Callable[[], T_Result],
        gplus_user: typing.Callable[[], T_Result],
        gplus_disabled_by_admin: typing.Callable[[], T_Result],
        google_apps_user: typing.Callable[[], T_Result],
        google_apps_self_managed_user: typing.Callable[[], T_Result],
        google_family_user: typing.Callable[[], T_Result],
        google_family_child_user: typing.Callable[[], T_Result],
        google_apps_admin_disabled: typing.Callable[[], T_Result],
        google_one_user: typing.Callable[[], T_Result],
        google_family_converted_child_user: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is AppsPeopleOzExternalMergedpeopleapiReadOnlyProfileInfoOwnerUserTypeItem.OWNER_USER_TYPE_UNKNOWN:
            return owner_user_type_unknown()
        if self is AppsPeopleOzExternalMergedpeopleapiReadOnlyProfileInfoOwnerUserTypeItem.GOOGLE_USER:
            return google_user()
        if self is AppsPeopleOzExternalMergedpeopleapiReadOnlyProfileInfoOwnerUserTypeItem.GPLUS_USER:
            return gplus_user()
        if self is AppsPeopleOzExternalMergedpeopleapiReadOnlyProfileInfoOwnerUserTypeItem.GPLUS_DISABLED_BY_ADMIN:
            return gplus_disabled_by_admin()
        if self is AppsPeopleOzExternalMergedpeopleapiReadOnlyProfileInfoOwnerUserTypeItem.GOOGLE_APPS_USER:
            return google_apps_user()
        if (
            self
            is AppsPeopleOzExternalMergedpeopleapiReadOnlyProfileInfoOwnerUserTypeItem.GOOGLE_APPS_SELF_MANAGED_USER
        ):
            return google_apps_self_managed_user()
        if self is AppsPeopleOzExternalMergedpeopleapiReadOnlyProfileInfoOwnerUserTypeItem.GOOGLE_FAMILY_USER:
            return google_family_user()
        if self is AppsPeopleOzExternalMergedpeopleapiReadOnlyProfileInfoOwnerUserTypeItem.GOOGLE_FAMILY_CHILD_USER:
            return google_family_child_user()
        if self is AppsPeopleOzExternalMergedpeopleapiReadOnlyProfileInfoOwnerUserTypeItem.GOOGLE_APPS_ADMIN_DISABLED:
            return google_apps_admin_disabled()
        if self is AppsPeopleOzExternalMergedpeopleapiReadOnlyProfileInfoOwnerUserTypeItem.GOOGLE_ONE_USER:
            return google_one_user()
        if (
            self
            is AppsPeopleOzExternalMergedpeopleapiReadOnlyProfileInfoOwnerUserTypeItem.GOOGLE_FAMILY_CONVERTED_CHILD_USER
        ):
            return google_family_converted_child_user()
