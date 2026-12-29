

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class SessionsCreateSessionTokenFromTemplateResponseObject(enum.StrEnum):
    TOKEN = "token"

    def visit(self, token: typing.Callable[[], T_Result]) -> T_Result:
        if self is SessionsCreateSessionTokenFromTemplateResponseObject.TOKEN:
            return token()
