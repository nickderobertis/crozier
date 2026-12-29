

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class QueryAnchorQueryType(enum.StrEnum):
    ANCHOR_SEARCH = "anchorSearch"

    def visit(self, anchor_search: typing.Callable[[], T_Result]) -> T_Result:
        if self is QueryAnchorQueryType.ANCHOR_SEARCH:
            return anchor_search()
