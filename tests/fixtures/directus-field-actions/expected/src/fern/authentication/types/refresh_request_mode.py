

import typing

from ...core import enum

T_Result = typing.TypeVar("T_Result")


class RefreshRequestMode(enum.StrEnum):
    """
    Whether to submit and retrieve the refresh token in the JSON response, or in a httpOnly cookie.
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
        if self is RefreshRequestMode.JSON:
            return json()
        if self is RefreshRequestMode.COOKIE:
            return cookie()
        if self is RefreshRequestMode.SESSION:
            return session()
