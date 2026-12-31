

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class RouteMigrationManifestRoutesItemMethodsItem(enum.StrEnum):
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
        if self is RouteMigrationManifestRoutesItemMethodsItem.GET:
            return get()
        if self is RouteMigrationManifestRoutesItemMethodsItem.HEAD:
            return head()
        if self is RouteMigrationManifestRoutesItemMethodsItem.POST:
            return post()
        if self is RouteMigrationManifestRoutesItemMethodsItem.PUT:
            return put()
        if self is RouteMigrationManifestRoutesItemMethodsItem.PATCH:
            return patch()
        if self is RouteMigrationManifestRoutesItemMethodsItem.DELETE:
            return delete()
        if self is RouteMigrationManifestRoutesItemMethodsItem.OPTIONS:
            return options()
