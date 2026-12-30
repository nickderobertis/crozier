

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class VideoContentSearchVideoInfoVideoType(enum.StrEnum):
    UNKNOWN = "UNKNOWN"
    LISTICLE = "LISTICLE"
    INSTRUCTION = "INSTRUCTION"
    SPORTS = "SPORTS"
    SINGLE_PRODUCT_RESEARCH = "SINGLE_PRODUCT_RESEARCH"
    EDU = "EDU"

    def visit(
        self,
        unknown: typing.Callable[[], T_Result],
        listicle: typing.Callable[[], T_Result],
        instruction: typing.Callable[[], T_Result],
        sports: typing.Callable[[], T_Result],
        single_product_research: typing.Callable[[], T_Result],
        edu: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is VideoContentSearchVideoInfoVideoType.UNKNOWN:
            return unknown()
        if self is VideoContentSearchVideoInfoVideoType.LISTICLE:
            return listicle()
        if self is VideoContentSearchVideoInfoVideoType.INSTRUCTION:
            return instruction()
        if self is VideoContentSearchVideoInfoVideoType.SPORTS:
            return sports()
        if self is VideoContentSearchVideoInfoVideoType.SINGLE_PRODUCT_RESEARCH:
            return single_product_research()
        if self is VideoContentSearchVideoInfoVideoType.EDU:
            return edu()
