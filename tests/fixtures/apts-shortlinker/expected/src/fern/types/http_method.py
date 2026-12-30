

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class HttpMethod(enum.StrEnum):
    """
    HTTP 方法枚举
    """

    GET = "GET"
    POST = "POST"
    PUT = "PUT"
    DELETE = "DELETE"
    PATCH = "PATCH"
    HEAD = "HEAD"
    OPTIONS = "OPTIONS"

    def visit(
        self,
        get: typing.Callable[[], T_Result],
        post: typing.Callable[[], T_Result],
        put: typing.Callable[[], T_Result],
        delete: typing.Callable[[], T_Result],
        patch: typing.Callable[[], T_Result],
        head: typing.Callable[[], T_Result],
        options: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is HttpMethod.GET:
            return get()
        if self is HttpMethod.POST:
            return post()
        if self is HttpMethod.PUT:
            return put()
        if self is HttpMethod.DELETE:
            return delete()
        if self is HttpMethod.PATCH:
            return patch()
        if self is HttpMethod.HEAD:
            return head()
        if self is HttpMethod.OPTIONS:
            return options()
