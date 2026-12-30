

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class UsageKind(enum.StrEnum):
    GENERATION = "generation"
    QUERY = "query"

    def visit(self, generation: typing.Callable[[], T_Result], query: typing.Callable[[], T_Result]) -> T_Result:
        if self is UsageKind.GENERATION:
            return generation()
        if self is UsageKind.QUERY:
            return query()
