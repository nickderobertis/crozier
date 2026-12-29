

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class HttpElementLocation(enum.StrEnum):
    """
    The location of the API key. This enum is not supported in Gemini API.
    """

    HTTP_IN_UNSPECIFIED = "HTTP_IN_UNSPECIFIED"
    HTTP_IN_QUERY = "HTTP_IN_QUERY"
    HTTP_IN_HEADER = "HTTP_IN_HEADER"
    HTTP_IN_PATH = "HTTP_IN_PATH"
    HTTP_IN_BODY = "HTTP_IN_BODY"
    HTTP_IN_COOKIE = "HTTP_IN_COOKIE"

    def visit(
        self,
        http_in_unspecified: typing.Callable[[], T_Result],
        http_in_query: typing.Callable[[], T_Result],
        http_in_header: typing.Callable[[], T_Result],
        http_in_path: typing.Callable[[], T_Result],
        http_in_body: typing.Callable[[], T_Result],
        http_in_cookie: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is HttpElementLocation.HTTP_IN_UNSPECIFIED:
            return http_in_unspecified()
        if self is HttpElementLocation.HTTP_IN_QUERY:
            return http_in_query()
        if self is HttpElementLocation.HTTP_IN_HEADER:
            return http_in_header()
        if self is HttpElementLocation.HTTP_IN_PATH:
            return http_in_path()
        if self is HttpElementLocation.HTTP_IN_BODY:
            return http_in_body()
        if self is HttpElementLocation.HTTP_IN_COOKIE:
            return http_in_cookie()
