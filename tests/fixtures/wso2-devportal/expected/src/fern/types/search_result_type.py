

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class SearchResultType(enum.StrEnum):
    DOC = "DOC"
    API = "API"

    def visit(self, doc: typing.Callable[[], T_Result], api: typing.Callable[[], T_Result]) -> T_Result:
        if self is SearchResultType.DOC:
            return doc()
        if self is SearchResultType.API:
            return api()
