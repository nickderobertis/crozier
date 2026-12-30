

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class QueryPublicKeyHashQueryType(enum.StrEnum):
    PUBLIC_KEY_HASH_SEARCH = "publicKeyHashSearch"

    def visit(self, public_key_hash_search: typing.Callable[[], T_Result]) -> T_Result:
        if self is QueryPublicKeyHashQueryType.PUBLIC_KEY_HASH_SEARCH:
            return public_key_hash_search()
