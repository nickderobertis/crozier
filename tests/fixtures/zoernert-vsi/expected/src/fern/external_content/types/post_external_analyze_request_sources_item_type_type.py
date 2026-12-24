

import typing

from ...core import enum

T_Result = typing.TypeVar("T_Result")


class PostExternalAnalyzeRequestSourcesItemTypeType(enum.StrEnum):
    URL = "url"
    SEARCH = "search"

    def visit(self, url: typing.Callable[[], T_Result], search: typing.Callable[[], T_Result]) -> T_Result:
        if self is PostExternalAnalyzeRequestSourcesItemTypeType.URL:
            return url()
        if self is PostExternalAnalyzeRequestSourcesItemTypeType.SEARCH:
            return search()
