

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class PluginConfigPropertyFormat(enum.StrEnum):
    PASSWORD = "password"
    URI = "uri"
    EMAIL = "email"

    def visit(
        self,
        password: typing.Callable[[], T_Result],
        uri: typing.Callable[[], T_Result],
        email: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is PluginConfigPropertyFormat.PASSWORD:
            return password()
        if self is PluginConfigPropertyFormat.URI:
            return uri()
        if self is PluginConfigPropertyFormat.EMAIL:
            return email()
