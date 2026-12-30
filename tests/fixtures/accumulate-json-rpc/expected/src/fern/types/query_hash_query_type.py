

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class QueryHashQueryType(enum.StrEnum):
    MESSAGE_HASH_SEARCH = "messageHashSearch"

    def visit(self, message_hash_search: typing.Callable[[], T_Result]) -> T_Result:
        if self is QueryHashQueryType.MESSAGE_HASH_SEARCH:
            return message_hash_search()
