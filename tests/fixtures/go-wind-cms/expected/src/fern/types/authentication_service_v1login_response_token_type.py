

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class AuthenticationServiceV1LoginResponseTokenType(enum.StrEnum):
    """
    令牌的类型，该值大小写不敏感，必选项，可以是bearer类型或mac类型，通常只是字符串“Bearer”。
    """

    BEARER = "bearer"
    MAC = "mac"

    def visit(self, bearer: typing.Callable[[], T_Result], mac: typing.Callable[[], T_Result]) -> T_Result:
        if self is AuthenticationServiceV1LoginResponseTokenType.BEARER:
            return bearer()
        if self is AuthenticationServiceV1LoginResponseTokenType.MAC:
            return mac()
