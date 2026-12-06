

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class VectorStoreFileBatchObjectObject(enum.StrEnum):
    """
    The object type, which is always `vector_store.file_batch`.
    """

    VECTOR_STORE_FILES_BATCH = "vector_store.files_batch"

    def visit(self, vector_store_files_batch: typing.Callable[[], T_Result]) -> T_Result:
        if self is VectorStoreFileBatchObjectObject.VECTOR_STORE_FILES_BATCH:
            return vector_store_files_batch()
