

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class CustomSimilaritySettingsRule(enum.StrEnum):
    IS_NOT_SIMILAR_TO = "is_not_similar_to"
    IS_SIMILAR_TO = "is_similar_to"

    def visit(
        self, is_not_similar_to: typing.Callable[[], T_Result], is_similar_to: typing.Callable[[], T_Result]
    ) -> T_Result:
        if self is CustomSimilaritySettingsRule.IS_NOT_SIMILAR_TO:
            return is_not_similar_to()
        if self is CustomSimilaritySettingsRule.IS_SIMILAR_TO:
            return is_similar_to()
