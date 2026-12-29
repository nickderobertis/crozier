

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class ContextCollectionVectorVectorTypeOwner(enum.StrEnum):
    PGCONTEXT = "pgcontext"
    PGVECTOR = "pgvector"

    def visit(self, pgcontext: typing.Callable[[], T_Result], pgvector: typing.Callable[[], T_Result]) -> T_Result:
        if self is ContextCollectionVectorVectorTypeOwner.PGCONTEXT:
            return pgcontext()
        if self is ContextCollectionVectorVectorTypeOwner.PGVECTOR:
            return pgvector()
