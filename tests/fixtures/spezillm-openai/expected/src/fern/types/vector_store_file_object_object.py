

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class VectorStoreFileObjectObject(enum.StrEnum):
    """
    The object type, which is always `vector_store.file`.
    """

    VECTOR_STORE_FILE = "vector_store.file"

    def visit(self, vector_store_file: typing.Callable[[], T_Result]) -> T_Result:
        if self is VectorStoreFileObjectObject.VECTOR_STORE_FILE:
            return vector_store_file()
