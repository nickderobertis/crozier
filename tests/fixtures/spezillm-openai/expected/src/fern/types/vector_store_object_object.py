

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class VectorStoreObjectObject(enum.StrEnum):
    """
    The object type, which is always `vector_store`.
    """

    VECTOR_STORE = "vector_store"

    def visit(self, vector_store: typing.Callable[[], T_Result]) -> T_Result:
        if self is VectorStoreObjectObject.VECTOR_STORE:
            return vector_store()
