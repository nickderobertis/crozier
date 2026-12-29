

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class QueryPublicKeyQueryType(enum.StrEnum):
    PUBLIC_KEY_SEARCH = "publicKeySearch"

    def visit(self, public_key_search: typing.Callable[[], T_Result]) -> T_Result:
        if self is QueryPublicKeyQueryType.PUBLIC_KEY_SEARCH:
            return public_key_search()
