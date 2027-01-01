

import typing

from ...core import enum

T_Result = typing.TypeVar("T_Result")


class ApiV1ProjectsFeaturesListRequestTagStrategy(enum.StrEnum):
    UNION = "UNION"
    INTERSECTION = "INTERSECTION"

    def visit(self, union: typing.Callable[[], T_Result], intersection: typing.Callable[[], T_Result]) -> T_Result:
        if self is ApiV1ProjectsFeaturesListRequestTagStrategy.UNION:
            return union()
        if self is ApiV1ProjectsFeaturesListRequestTagStrategy.INTERSECTION:
            return intersection()
