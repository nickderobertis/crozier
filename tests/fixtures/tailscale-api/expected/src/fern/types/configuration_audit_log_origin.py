

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class ConfigurationAuditLogOrigin(enum.StrEnum):
    """
    The initiator of the action that generated the event, typically an API or user interface, like the Tailscale admin panel.
    """

    ADMIN_CONSOLE = "ADMIN_CONSOLE"
    CONFIG_API = "CONFIG_API"
    CONTROL = "CONTROL"
    IDENTITY_PROVIDER = "IDENTITY_PROVIDER"
    NODE = "NODE"
    SUPPORT_REQUEST = "SUPPORT_REQUEST"
    STRIPE = "STRIPE"
    SECURITY_NOTIFICATION = "SECURITY_NOTIFICATION"
    LEGAL_NOTIFICATION = "LEGAL_NOTIFICATION"

    def visit(
        self,
        admin_console: typing.Callable[[], T_Result],
        config_api: typing.Callable[[], T_Result],
        control: typing.Callable[[], T_Result],
        identity_provider: typing.Callable[[], T_Result],
        node: typing.Callable[[], T_Result],
        support_request: typing.Callable[[], T_Result],
        stripe: typing.Callable[[], T_Result],
        security_notification: typing.Callable[[], T_Result],
        legal_notification: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is ConfigurationAuditLogOrigin.ADMIN_CONSOLE:
            return admin_console()
        if self is ConfigurationAuditLogOrigin.CONFIG_API:
            return config_api()
        if self is ConfigurationAuditLogOrigin.CONTROL:
            return control()
        if self is ConfigurationAuditLogOrigin.IDENTITY_PROVIDER:
            return identity_provider()
        if self is ConfigurationAuditLogOrigin.NODE:
            return node()
        if self is ConfigurationAuditLogOrigin.SUPPORT_REQUEST:
            return support_request()
        if self is ConfigurationAuditLogOrigin.STRIPE:
            return stripe()
        if self is ConfigurationAuditLogOrigin.SECURITY_NOTIFICATION:
            return security_notification()
        if self is ConfigurationAuditLogOrigin.LEGAL_NOTIFICATION:
            return legal_notification()
