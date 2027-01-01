

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class ConfigurationAuditLogAction(enum.StrEnum):
    """
    The type of change attempted against the `target`.
    """

    LOGIN = "LOGIN"
    LOGOUT = "LOGOUT"
    CREATE = "CREATE"
    UPDATE = "UPDATE"
    DELETE = "DELETE"
    CANCEL = "CANCEL"
    REVOKE = "REVOKE"
    APPROVE = "APPROVE"
    SUSPEND = "SUSPEND"
    RESTORE = "RESTORE"
    ENABLE = "ENABLE"
    DISABLE = "DISABLE"
    ACCEPT = "ACCEPT"
    EXPIRED = "EXPIRED"
    PUSH_USER = "PUSH_USER"
    PUSH_GROUP = "PUSH_GROUP"
    VERIFY = "VERIFY"
    JOIN_WAITLIST = "JOIN_WAITLIST"
    INVITE = "INVITE"
    JOIN = "JOIN"
    LEAVE = "LEAVE"
    RESEND = "RESEND"
    MIGRATE_AUTH_PROVIDER = "MIGRATE_AUTH_PROVIDER"

    def visit(
        self,
        login: typing.Callable[[], T_Result],
        logout: typing.Callable[[], T_Result],
        create: typing.Callable[[], T_Result],
        update: typing.Callable[[], T_Result],
        delete: typing.Callable[[], T_Result],
        cancel: typing.Callable[[], T_Result],
        revoke: typing.Callable[[], T_Result],
        approve: typing.Callable[[], T_Result],
        suspend: typing.Callable[[], T_Result],
        restore: typing.Callable[[], T_Result],
        enable: typing.Callable[[], T_Result],
        disable: typing.Callable[[], T_Result],
        accept: typing.Callable[[], T_Result],
        expired: typing.Callable[[], T_Result],
        push_user: typing.Callable[[], T_Result],
        push_group: typing.Callable[[], T_Result],
        verify: typing.Callable[[], T_Result],
        join_waitlist: typing.Callable[[], T_Result],
        invite: typing.Callable[[], T_Result],
        join: typing.Callable[[], T_Result],
        leave: typing.Callable[[], T_Result],
        resend: typing.Callable[[], T_Result],
        migrate_auth_provider: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is ConfigurationAuditLogAction.LOGIN:
            return login()
        if self is ConfigurationAuditLogAction.LOGOUT:
            return logout()
        if self is ConfigurationAuditLogAction.CREATE:
            return create()
        if self is ConfigurationAuditLogAction.UPDATE:
            return update()
        if self is ConfigurationAuditLogAction.DELETE:
            return delete()
        if self is ConfigurationAuditLogAction.CANCEL:
            return cancel()
        if self is ConfigurationAuditLogAction.REVOKE:
            return revoke()
        if self is ConfigurationAuditLogAction.APPROVE:
            return approve()
        if self is ConfigurationAuditLogAction.SUSPEND:
            return suspend()
        if self is ConfigurationAuditLogAction.RESTORE:
            return restore()
        if self is ConfigurationAuditLogAction.ENABLE:
            return enable()
        if self is ConfigurationAuditLogAction.DISABLE:
            return disable()
        if self is ConfigurationAuditLogAction.ACCEPT:
            return accept()
        if self is ConfigurationAuditLogAction.EXPIRED:
            return expired()
        if self is ConfigurationAuditLogAction.PUSH_USER:
            return push_user()
        if self is ConfigurationAuditLogAction.PUSH_GROUP:
            return push_group()
        if self is ConfigurationAuditLogAction.VERIFY:
            return verify()
        if self is ConfigurationAuditLogAction.JOIN_WAITLIST:
            return join_waitlist()
        if self is ConfigurationAuditLogAction.INVITE:
            return invite()
        if self is ConfigurationAuditLogAction.JOIN:
            return join()
        if self is ConfigurationAuditLogAction.LEAVE:
            return leave()
        if self is ConfigurationAuditLogAction.RESEND:
            return resend()
        if self is ConfigurationAuditLogAction.MIGRATE_AUTH_PROVIDER:
            return migrate_auth_provider()
