

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class ScriptRole(enum.StrEnum):
    AUTHENTICATION = "authentication"
    SESSION_VALIDATION = "sessionValidation"
    RECORDED_LOGIN = "recordedLogin"

    def visit(
        self,
        authentication: typing.Callable[[], T_Result],
        session_validation: typing.Callable[[], T_Result],
        recorded_login: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is ScriptRole.AUTHENTICATION:
            return authentication()
        if self is ScriptRole.SESSION_VALIDATION:
            return session_validation()
        if self is ScriptRole.RECORDED_LOGIN:
            return recorded_login()
