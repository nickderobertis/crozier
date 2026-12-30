

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class MapsQualitySpecialWordsProtoPosition(enum.StrEnum):
    AFFIX = "AFFIX"
    PREFIX = "PREFIX"
    SUFFIX = "SUFFIX"

    def visit(
        self,
        affix: typing.Callable[[], T_Result],
        prefix: typing.Callable[[], T_Result],
        suffix: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is MapsQualitySpecialWordsProtoPosition.AFFIX:
            return affix()
        if self is MapsQualitySpecialWordsProtoPosition.PREFIX:
            return prefix()
        if self is MapsQualitySpecialWordsProtoPosition.SUFFIX:
            return suffix()
