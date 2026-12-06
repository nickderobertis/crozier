

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class AuditLogActorType(enum.StrEnum):
    """
    The type of actor. Is either `session` or `api_key`.
    """

    SESSION = "session"
    API_KEY = "api_key"

    def visit(self, session: typing.Callable[[], T_Result], api_key: typing.Callable[[], T_Result]) -> T_Result:
        if self is AuditLogActorType.SESSION:
            return session()
        if self is AuditLogActorType.API_KEY:
            return api_key()
