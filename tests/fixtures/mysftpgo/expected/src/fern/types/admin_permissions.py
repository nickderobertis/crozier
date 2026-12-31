

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class AdminPermissions(enum.StrEnum):
    """
    Admin permissions:
      * `*` - all permissions are granted
      * `add_users` - add new users is allowed
      * `edit_users` - change existing users is allowed
      * `del_users` - remove users is allowed
      * `view_users` - list users is allowed
      * `view_conns` - list active connections is allowed
      * `close_conns` - close active connections is allowed
      * `view_status` - view the server status is allowed
      * `manage_admins` - manage other admins is allowed
      * `manage_apikeys` - manage API keys is allowed
      * `quota_scans` - view and start quota scans is allowed
      * `manage_system` - backups and restores are allowed
      * `manage_defender` - remove ip from the dynamic blocklist is allowed
      * `view_defender` - list the dynamic blocklist is allowed
      * `retention_checks` - view and start retention checks is allowed
      * `metadata_checks` - view and start metadata checks is allowed
      * `view_events` - view and search filesystem and provider events is allowed
    """

    ALL = "*"
    ADD_USERS = "add_users"
    EDIT_USERS = "edit_users"
    DEL_USERS = "del_users"
    VIEW_USERS = "view_users"
    VIEW_CONNS = "view_conns"
    CLOSE_CONNS = "close_conns"
    VIEW_STATUS = "view_status"
    MANAGE_ADMINS = "manage_admins"
    MANAGE_APIKEYS = "manage_apikeys"
    QUOTA_SCANS = "quota_scans"
    MANAGE_SYSTEM = "manage_system"
    MANAGE_DEFENDER = "manage_defender"
    VIEW_DEFENDER = "view_defender"
    RETENTION_CHECKS = "retention_checks"
    METADATA_CHECKS = "metadata_checks"
    VIEW_EVENTS = "view_events"

    def visit(
        self,
        all_: typing.Callable[[], T_Result],
        add_users: typing.Callable[[], T_Result],
        edit_users: typing.Callable[[], T_Result],
        del_users: typing.Callable[[], T_Result],
        view_users: typing.Callable[[], T_Result],
        view_conns: typing.Callable[[], T_Result],
        close_conns: typing.Callable[[], T_Result],
        view_status: typing.Callable[[], T_Result],
        manage_admins: typing.Callable[[], T_Result],
        manage_apikeys: typing.Callable[[], T_Result],
        quota_scans: typing.Callable[[], T_Result],
        manage_system: typing.Callable[[], T_Result],
        manage_defender: typing.Callable[[], T_Result],
        view_defender: typing.Callable[[], T_Result],
        retention_checks: typing.Callable[[], T_Result],
        metadata_checks: typing.Callable[[], T_Result],
        view_events: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is AdminPermissions.ALL:
            return all_()
        if self is AdminPermissions.ADD_USERS:
            return add_users()
        if self is AdminPermissions.EDIT_USERS:
            return edit_users()
        if self is AdminPermissions.DEL_USERS:
            return del_users()
        if self is AdminPermissions.VIEW_USERS:
            return view_users()
        if self is AdminPermissions.VIEW_CONNS:
            return view_conns()
        if self is AdminPermissions.CLOSE_CONNS:
            return close_conns()
        if self is AdminPermissions.VIEW_STATUS:
            return view_status()
        if self is AdminPermissions.MANAGE_ADMINS:
            return manage_admins()
        if self is AdminPermissions.MANAGE_APIKEYS:
            return manage_apikeys()
        if self is AdminPermissions.QUOTA_SCANS:
            return quota_scans()
        if self is AdminPermissions.MANAGE_SYSTEM:
            return manage_system()
        if self is AdminPermissions.MANAGE_DEFENDER:
            return manage_defender()
        if self is AdminPermissions.VIEW_DEFENDER:
            return view_defender()
        if self is AdminPermissions.RETENTION_CHECKS:
            return retention_checks()
        if self is AdminPermissions.METADATA_CHECKS:
            return metadata_checks()
        if self is AdminPermissions.VIEW_EVENTS:
            return view_events()
