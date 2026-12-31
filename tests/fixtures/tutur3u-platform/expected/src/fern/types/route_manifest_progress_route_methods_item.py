

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class RouteManifestProgressRouteMethodsItem(enum.StrEnum):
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
        if self is RouteManifestProgressRouteMethodsItem.GET:
            return get()
        if self is RouteManifestProgressRouteMethodsItem.HEAD:
            return head()
        if self is RouteManifestProgressRouteMethodsItem.POST:
            return post()
        if self is RouteManifestProgressRouteMethodsItem.PUT:
            return put()
        if self is RouteManifestProgressRouteMethodsItem.PATCH:
            return patch()
        if self is RouteManifestProgressRouteMethodsItem.DELETE:
            return delete()
        if self is RouteManifestProgressRouteMethodsItem.OPTIONS:
            return options()
