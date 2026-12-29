

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class BenchmarkCollectionType(enum.StrEnum):
    COOKBOOK = "cookbook"
    RECIPE = "recipe"

    def visit(self, cookbook: typing.Callable[[], T_Result], recipe: typing.Callable[[], T_Result]) -> T_Result:
        if self is BenchmarkCollectionType.COOKBOOK:
            return cookbook()
        if self is BenchmarkCollectionType.RECIPE:
            return recipe()
