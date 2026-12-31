

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class ConfigurationAuditLogActorType(enum.StrEnum):
    """
    The entity type of the actor.
    """

    USER = "USER"
    NODE = "NODE"
    AUTOMATED_WORKER = "AUTOMATED_WORKER"
    OAUTH_CLIENT = "OAUTH_CLIENT"
    SCIM = "SCIM"
    MULLVAD = "MULLVAD"
    LOGSTREAM = "LOGSTREAM"
    SECRET_SCANNER = "SECRET_SCANNER"

    def visit(
        self,
        user: typing.Callable[[], T_Result],
        node: typing.Callable[[], T_Result],
        automated_worker: typing.Callable[[], T_Result],
        oauth_client: typing.Callable[[], T_Result],
        scim: typing.Callable[[], T_Result],
        mullvad: typing.Callable[[], T_Result],
        logstream: typing.Callable[[], T_Result],
        secret_scanner: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is ConfigurationAuditLogActorType.USER:
            return user()
        if self is ConfigurationAuditLogActorType.NODE:
            return node()
        if self is ConfigurationAuditLogActorType.AUTOMATED_WORKER:
            return automated_worker()
        if self is ConfigurationAuditLogActorType.OAUTH_CLIENT:
            return oauth_client()
        if self is ConfigurationAuditLogActorType.SCIM:
            return scim()
        if self is ConfigurationAuditLogActorType.MULLVAD:
            return mullvad()
        if self is ConfigurationAuditLogActorType.LOGSTREAM:
            return logstream()
        if self is ConfigurationAuditLogActorType.SECRET_SCANNER:
            return secret_scanner()
