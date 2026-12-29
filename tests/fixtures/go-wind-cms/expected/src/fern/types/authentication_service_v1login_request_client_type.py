

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class AuthenticationServiceV1LoginRequestClientType(enum.StrEnum):
    """
    客户端类型
    """

    ADMIN = "admin"
    APP = "app"

    def visit(self, admin: typing.Callable[[], T_Result], app: typing.Callable[[], T_Result]) -> T_Result:
        if self is AuthenticationServiceV1LoginRequestClientType.ADMIN:
            return admin()
        if self is AuthenticationServiceV1LoginRequestClientType.APP:
            return app()
