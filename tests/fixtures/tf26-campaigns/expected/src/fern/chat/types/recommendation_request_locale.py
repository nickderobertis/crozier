

import typing

from ...core import enum

T_Result = typing.TypeVar("T_Result")


class RecommendationRequestLocale(enum.StrEnum):
    EN = "en"
    TR = "tr"

    def visit(self, en: typing.Callable[[], T_Result], tr: typing.Callable[[], T_Result]) -> T_Result:
        if self is RecommendationRequestLocale.EN:
            return en()
        if self is RecommendationRequestLocale.TR:
            return tr()
