

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class LogicalResultFileCardinality(enum.StrEnum):
    ONE = "one"
    MANY = "many"

    def visit(self, one: typing.Callable[[], T_Result], many: typing.Callable[[], T_Result]) -> T_Result:
        if self is LogicalResultFileCardinality.ONE:
            return one()
        if self is LogicalResultFileCardinality.MANY:
            return many()
