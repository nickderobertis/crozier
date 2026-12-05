

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class DeleteVectorStoreResponseObject(enum.StrEnum):
    VECTOR_STORE_DELETED = "vector_store.deleted"

    def visit(self, vector_store_deleted: typing.Callable[[], T_Result]) -> T_Result:
        if self is DeleteVectorStoreResponseObject.VECTOR_STORE_DELETED:
            return vector_store_deleted()
