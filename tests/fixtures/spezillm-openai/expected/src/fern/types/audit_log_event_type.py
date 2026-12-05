

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class AuditLogEventType(enum.StrEnum):
    """
    The event type.
    """

    API_KEY_CREATED = "api_key.created"
    API_KEY_UPDATED = "api_key.updated"
    API_KEY_DELETED = "api_key.deleted"
    INVITE_SENT = "invite.sent"
    INVITE_ACCEPTED = "invite.accepted"
    INVITE_DELETED = "invite.deleted"
    LOGIN_SUCCEEDED = "login.succeeded"
    LOGIN_FAILED = "login.failed"
    LOGOUT_SUCCEEDED = "logout.succeeded"
    LOGOUT_FAILED = "logout.failed"
    ORGANIZATION_UPDATED = "organization.updated"
    PROJECT_CREATED = "project.created"
    PROJECT_UPDATED = "project.updated"
    PROJECT_ARCHIVED = "project.archived"
    SERVICE_ACCOUNT_CREATED = "service_account.created"
    SERVICE_ACCOUNT_UPDATED = "service_account.updated"
    SERVICE_ACCOUNT_DELETED = "service_account.deleted"
    RATE_LIMIT_UPDATED = "rate_limit.updated"
    RATE_LIMIT_DELETED = "rate_limit.deleted"
    USER_ADDED = "user.added"
    USER_UPDATED = "user.updated"
    USER_DELETED = "user.deleted"

    def visit(
        self,
        api_key_created: typing.Callable[[], T_Result],
        api_key_updated: typing.Callable[[], T_Result],
        api_key_deleted: typing.Callable[[], T_Result],
        invite_sent: typing.Callable[[], T_Result],
        invite_accepted: typing.Callable[[], T_Result],
        invite_deleted: typing.Callable[[], T_Result],
        login_succeeded: typing.Callable[[], T_Result],
        login_failed: typing.Callable[[], T_Result],
        logout_succeeded: typing.Callable[[], T_Result],
        logout_failed: typing.Callable[[], T_Result],
        organization_updated: typing.Callable[[], T_Result],
        project_created: typing.Callable[[], T_Result],
        project_updated: typing.Callable[[], T_Result],
        project_archived: typing.Callable[[], T_Result],
        service_account_created: typing.Callable[[], T_Result],
        service_account_updated: typing.Callable[[], T_Result],
        service_account_deleted: typing.Callable[[], T_Result],
        rate_limit_updated: typing.Callable[[], T_Result],
        rate_limit_deleted: typing.Callable[[], T_Result],
        user_added: typing.Callable[[], T_Result],
        user_updated: typing.Callable[[], T_Result],
        user_deleted: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is AuditLogEventType.API_KEY_CREATED:
            return api_key_created()
        if self is AuditLogEventType.API_KEY_UPDATED:
            return api_key_updated()
        if self is AuditLogEventType.API_KEY_DELETED:
            return api_key_deleted()
        if self is AuditLogEventType.INVITE_SENT:
            return invite_sent()
        if self is AuditLogEventType.INVITE_ACCEPTED:
            return invite_accepted()
        if self is AuditLogEventType.INVITE_DELETED:
            return invite_deleted()
        if self is AuditLogEventType.LOGIN_SUCCEEDED:
            return login_succeeded()
        if self is AuditLogEventType.LOGIN_FAILED:
            return login_failed()
        if self is AuditLogEventType.LOGOUT_SUCCEEDED:
            return logout_succeeded()
        if self is AuditLogEventType.LOGOUT_FAILED:
            return logout_failed()
        if self is AuditLogEventType.ORGANIZATION_UPDATED:
            return organization_updated()
        if self is AuditLogEventType.PROJECT_CREATED:
            return project_created()
        if self is AuditLogEventType.PROJECT_UPDATED:
            return project_updated()
        if self is AuditLogEventType.PROJECT_ARCHIVED:
            return project_archived()
        if self is AuditLogEventType.SERVICE_ACCOUNT_CREATED:
            return service_account_created()
        if self is AuditLogEventType.SERVICE_ACCOUNT_UPDATED:
            return service_account_updated()
        if self is AuditLogEventType.SERVICE_ACCOUNT_DELETED:
            return service_account_deleted()
        if self is AuditLogEventType.RATE_LIMIT_UPDATED:
            return rate_limit_updated()
        if self is AuditLogEventType.RATE_LIMIT_DELETED:
            return rate_limit_deleted()
        if self is AuditLogEventType.USER_ADDED:
            return user_added()
        if self is AuditLogEventType.USER_UPDATED:
            return user_updated()
        if self is AuditLogEventType.USER_DELETED:
            return user_deleted()
