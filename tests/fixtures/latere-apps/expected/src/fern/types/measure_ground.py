

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class MeasureGround(enum.StrEnum):
    GALLERY_RULES = "gallery_rules"
    TERMS = "terms"
    LAW = "law"

    def visit(
        self,
        gallery_rules: typing.Callable[[], T_Result],
        terms: typing.Callable[[], T_Result],
        law: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is MeasureGround.GALLERY_RULES:
            return gallery_rules()
        if self is MeasureGround.TERMS:
            return terms()
        if self is MeasureGround.LAW:
            return law()
