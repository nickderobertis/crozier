

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class WebAppScriptRole(enum.StrEnum):
    """
    Type of the script
    """

    AUTHENTICATION = "authentication"
    SESSION_VALIDATION = "sessionValidation"
    RECORDED_LOGIN = "recordedLogin"

    def visit(
        self,
        authentication: typing.Callable[[], T_Result],
        session_validation: typing.Callable[[], T_Result],
        recorded_login: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is WebAppScriptRole.AUTHENTICATION:
            return authentication()
        if self is WebAppScriptRole.SESSION_VALIDATION:
            return session_validation()
        if self is WebAppScriptRole.RECORDED_LOGIN:
            return recorded_login()
