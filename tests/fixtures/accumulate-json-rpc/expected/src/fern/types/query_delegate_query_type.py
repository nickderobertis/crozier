

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class QueryDelegateQueryType(enum.StrEnum):
    DELEGATE_SEARCH = "delegateSearch"

    def visit(self, delegate_search: typing.Callable[[], T_Result]) -> T_Result:
        if self is QueryDelegateQueryType.DELEGATE_SEARCH:
            return delegate_search()
