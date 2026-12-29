

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class GeneratorConfigCpMode(enum.StrEnum):
    FIXED = "fixed"
    NR_NORMAL = "nr_normal"
    NR_EXTENDED = "nr_extended"

    def visit(
        self,
        fixed: typing.Callable[[], T_Result],
        nr_normal: typing.Callable[[], T_Result],
        nr_extended: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is GeneratorConfigCpMode.FIXED:
            return fixed()
        if self is GeneratorConfigCpMode.NR_NORMAL:
            return nr_normal()
        if self is GeneratorConfigCpMode.NR_EXTENDED:
            return nr_extended()
