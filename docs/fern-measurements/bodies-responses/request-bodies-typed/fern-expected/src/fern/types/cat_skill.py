

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class CatSkill(enum.StrEnum):
    LAZY = "lazy"
    KEEN = "keen"

    def visit(self, lazy: typing.Callable[[], T_Result], keen: typing.Callable[[], T_Result]) -> T_Result:
        if self is CatSkill.LAZY:
            return lazy()
        if self is CatSkill.KEEN:
            return keen()
