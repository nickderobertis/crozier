

import typing

from ...core import enum

T_Result = typing.TypeVar("T_Result")


class LogoutRequestMode(enum.StrEnum):
    """
    Whether the refresh token is submitted in the JSON response, or in a httpOnly cookie.
    """

    JSON = "json"
    COOKIE = "cookie"
    SESSION = "session"

    def visit(
        self,
        json: typing.Callable[[], T_Result],
        cookie: typing.Callable[[], T_Result],
        session: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is LogoutRequestMode.JSON:
            return json()
        if self is LogoutRequestMode.COOKIE:
            return cookie()
        if self is LogoutRequestMode.SESSION:
            return session()
