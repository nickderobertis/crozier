

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class ConfigurationAuditLogTargetType(enum.StrEnum):
    """
    The entity type of Target.
    """

    TAILNET = "TAILNET"
    USER = "USER"
    GROUP = "GROUP"
    NODE = "NODE"
    API_KEY = "API_KEY"
    INVITE = "INVITE"
    SHARE = "SHARE"
    BILLING = "BILLING"
    ADMIN_CONSOLE = "ADMIN_CONSOLE"
    WEB_INTERFACE = "WEB_INTERFACE"
    WEBHOOK_ENDPOINT = "WEBHOOK_ENDPOINT"
    FAILED_REQUEST = "FAILED_REQUEST"

    def visit(
        self,
        tailnet: typing.Callable[[], T_Result],
        user: typing.Callable[[], T_Result],
        group: typing.Callable[[], T_Result],
        node: typing.Callable[[], T_Result],
        api_key: typing.Callable[[], T_Result],
        invite: typing.Callable[[], T_Result],
        share: typing.Callable[[], T_Result],
        billing: typing.Callable[[], T_Result],
        admin_console: typing.Callable[[], T_Result],
        web_interface: typing.Callable[[], T_Result],
        webhook_endpoint: typing.Callable[[], T_Result],
        failed_request: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is ConfigurationAuditLogTargetType.TAILNET:
            return tailnet()
        if self is ConfigurationAuditLogTargetType.USER:
            return user()
        if self is ConfigurationAuditLogTargetType.GROUP:
            return group()
        if self is ConfigurationAuditLogTargetType.NODE:
            return node()
        if self is ConfigurationAuditLogTargetType.API_KEY:
            return api_key()
        if self is ConfigurationAuditLogTargetType.INVITE:
            return invite()
        if self is ConfigurationAuditLogTargetType.SHARE:
            return share()
        if self is ConfigurationAuditLogTargetType.BILLING:
            return billing()
        if self is ConfigurationAuditLogTargetType.ADMIN_CONSOLE:
            return admin_console()
        if self is ConfigurationAuditLogTargetType.WEB_INTERFACE:
            return web_interface()
        if self is ConfigurationAuditLogTargetType.WEBHOOK_ENDPOINT:
            return webhook_endpoint()
        if self is ConfigurationAuditLogTargetType.FAILED_REQUEST:
            return failed_request()
