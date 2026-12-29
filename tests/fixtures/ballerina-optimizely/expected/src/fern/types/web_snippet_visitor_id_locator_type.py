

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class WebSnippetVisitorIdLocatorType(enum.StrEnum):
    """
    (BETA) The type of identifer where the visitor id is located (e.g. cookies, query param)
    """

    COOKIE = "cookie"
    QUERY = "query"
    LOCAL_STORAGE = "localStorage"
    JS = "js"

    def visit(
        self,
        cookie: typing.Callable[[], T_Result],
        query: typing.Callable[[], T_Result],
        local_storage: typing.Callable[[], T_Result],
        js: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is WebSnippetVisitorIdLocatorType.COOKIE:
            return cookie()
        if self is WebSnippetVisitorIdLocatorType.QUERY:
            return query()
        if self is WebSnippetVisitorIdLocatorType.LOCAL_STORAGE:
            return local_storage()
        if self is WebSnippetVisitorIdLocatorType.JS:
            return js()
