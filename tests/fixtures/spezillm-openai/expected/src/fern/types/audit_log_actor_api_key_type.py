

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class AuditLogActorApiKeyType(enum.StrEnum):
    """
    The type of API key. Can be either `user` or `service_account`.
    """

    USER = "user"
    SERVICE_ACCOUNT = "service_account"

    def visit(self, user: typing.Callable[[], T_Result], service_account: typing.Callable[[], T_Result]) -> T_Result:
        if self is AuditLogActorApiKeyType.USER:
            return user()
        if self is AuditLogActorApiKeyType.SERVICE_ACCOUNT:
            return service_account()
