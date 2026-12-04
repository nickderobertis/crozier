

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class IpamGenericReleaseMethod(enum.StrEnum):
    GET = "get"
    POST = "post"
    PUT = "put"
    PATCH = "patch"
    DELETE = "delete"

    def visit(
        self,
        get: typing.Callable[[], T_Result],
        post: typing.Callable[[], T_Result],
        put: typing.Callable[[], T_Result],
        patch: typing.Callable[[], T_Result],
        delete: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is IpamGenericReleaseMethod.GET:
            return get()
        if self is IpamGenericReleaseMethod.POST:
            return post()
        if self is IpamGenericReleaseMethod.PUT:
            return put()
        if self is IpamGenericReleaseMethod.PATCH:
            return patch()
        if self is IpamGenericReleaseMethod.DELETE:
            return delete()
