

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class ProbeConfigRequestMethod(enum.StrEnum):
    """
    The HTTP method to use for the probe (e.g., `get`, `post`, etc.). Defaults to `get`
    """

    GET = "get"
    POST = "post"
    PUT = "put"
    DELETE = "delete"
    PATCH = "patch"
    HEAD = "head"

    def visit(
        self,
        get: typing.Callable[[], T_Result],
        post: typing.Callable[[], T_Result],
        put: typing.Callable[[], T_Result],
        delete: typing.Callable[[], T_Result],
        patch: typing.Callable[[], T_Result],
        head: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is ProbeConfigRequestMethod.GET:
            return get()
        if self is ProbeConfigRequestMethod.POST:
            return post()
        if self is ProbeConfigRequestMethod.PUT:
            return put()
        if self is ProbeConfigRequestMethod.DELETE:
            return delete()
        if self is ProbeConfigRequestMethod.PATCH:
            return patch()
        if self is ProbeConfigRequestMethod.HEAD:
            return head()
