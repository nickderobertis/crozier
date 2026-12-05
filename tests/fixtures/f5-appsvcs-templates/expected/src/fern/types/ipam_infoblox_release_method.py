

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class IpamInfobloxReleaseMethod(enum.StrEnum):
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
        if self is IpamInfobloxReleaseMethod.GET:
            return get()
        if self is IpamInfobloxReleaseMethod.POST:
            return post()
        if self is IpamInfobloxReleaseMethod.PUT:
            return put()
        if self is IpamInfobloxReleaseMethod.PATCH:
            return patch()
        if self is IpamInfobloxReleaseMethod.DELETE:
            return delete()
