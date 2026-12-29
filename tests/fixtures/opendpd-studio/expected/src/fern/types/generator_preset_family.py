

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class GeneratorPresetFamily(enum.StrEnum):
    NR = "nr"
    WIFI6 = "wifi6"
    WIFI7 = "wifi7"
    CUSTOM = "custom"

    def visit(
        self,
        nr: typing.Callable[[], T_Result],
        wifi6: typing.Callable[[], T_Result],
        wifi7: typing.Callable[[], T_Result],
        custom: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is GeneratorPresetFamily.NR:
            return nr()
        if self is GeneratorPresetFamily.WIFI6:
            return wifi6()
        if self is GeneratorPresetFamily.WIFI7:
            return wifi7()
        if self is GeneratorPresetFamily.CUSTOM:
            return custom()
