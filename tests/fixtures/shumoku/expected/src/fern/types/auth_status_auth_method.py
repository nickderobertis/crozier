

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class AuthStatusAuthMethod(enum.StrEnum):
    ANONYMOUS = "anonymous"
    PASSWORD = "password"
    BEARER = "bearer"
    PROXY = "proxy"

    def visit(
        self,
        anonymous: typing.Callable[[], T_Result],
        password: typing.Callable[[], T_Result],
        bearer: typing.Callable[[], T_Result],
        proxy: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is AuthStatusAuthMethod.ANONYMOUS:
            return anonymous()
        if self is AuthStatusAuthMethod.PASSWORD:
            return password()
        if self is AuthStatusAuthMethod.BEARER:
            return bearer()
        if self is AuthStatusAuthMethod.PROXY:
            return proxy()
