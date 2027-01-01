

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class RouteMigrationManifestRoutesItemMethod(enum.StrEnum):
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
        if self is RouteMigrationManifestRoutesItemMethod.GET:
            return get()
        if self is RouteMigrationManifestRoutesItemMethod.HEAD:
            return head()
        if self is RouteMigrationManifestRoutesItemMethod.POST:
            return post()
        if self is RouteMigrationManifestRoutesItemMethod.PUT:
            return put()
        if self is RouteMigrationManifestRoutesItemMethod.PATCH:
            return patch()
        if self is RouteMigrationManifestRoutesItemMethod.DELETE:
            return delete()
        if self is RouteMigrationManifestRoutesItemMethod.OPTIONS:
            return options()
