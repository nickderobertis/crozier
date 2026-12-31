

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class RouteManifestProgressRouteMethod(enum.StrEnum):
    GET = "GET"
    HEAD = "HEAD"
    POST = "POST"
    PUT = "PUT"
    PATCH = "PATCH"
    DELETE = "DELETE"
    OPTIONS = "OPTIONS"

    def visit(
        self,
        get: typing.Callable[[], T_Result],
        head: typing.Callable[[], T_Result],
        post: typing.Callable[[], T_Result],
        put: typing.Callable[[], T_Result],
        patch: typing.Callable[[], T_Result],
        delete: typing.Callable[[], T_Result],
        options: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is RouteManifestProgressRouteMethod.GET:
            return get()
        if self is RouteManifestProgressRouteMethod.HEAD:
            return head()
        if self is RouteManifestProgressRouteMethod.POST:
            return post()
        if self is RouteManifestProgressRouteMethod.PUT:
            return put()
        if self is RouteManifestProgressRouteMethod.PATCH:
            return patch()
        if self is RouteManifestProgressRouteMethod.DELETE:
            return delete()
        if self is RouteManifestProgressRouteMethod.OPTIONS:
            return options()
