

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class HttpSourceConfigMethodsItem(enum.StrEnum):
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
        if self is HttpSourceConfigMethodsItem.GET:
            return get()
        if self is HttpSourceConfigMethodsItem.POST:
            return post()
        if self is HttpSourceConfigMethodsItem.PUT:
            return put()
        if self is HttpSourceConfigMethodsItem.DELETE:
            return delete()
        if self is HttpSourceConfigMethodsItem.PATCH:
            return patch()
