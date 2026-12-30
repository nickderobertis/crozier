

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class EndpointRequestMethod(enum.StrEnum):
    GET = "GET"
    POST = "POST"
    PUT = "PUT"
    DELETE = "DELETE"
    PATCH = "PATCH"

    def visit(
        self,
        get: typing.Callable[[], T_Result],
        post: typing.Callable[[], T_Result],
        put: typing.Callable[[], T_Result],
        delete: typing.Callable[[], T_Result],
        patch: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is EndpointRequestMethod.GET:
            return get()
        if self is EndpointRequestMethod.POST:
            return post()
        if self is EndpointRequestMethod.PUT:
            return put()
        if self is EndpointRequestMethod.DELETE:
            return delete()
        if self is EndpointRequestMethod.PATCH:
            return patch()
