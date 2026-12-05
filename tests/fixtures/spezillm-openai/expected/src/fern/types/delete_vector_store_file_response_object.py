

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class DeleteVectorStoreFileResponseObject(enum.StrEnum):
    VECTOR_STORE_FILE_DELETED = "vector_store.file.deleted"

    def visit(self, vector_store_file_deleted: typing.Callable[[], T_Result]) -> T_Result:
        if self is DeleteVectorStoreFileResponseObject.VECTOR_STORE_FILE_DELETED:
            return vector_store_file_deleted()
