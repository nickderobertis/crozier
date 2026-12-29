

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class VideoContentSearchQnaAnchorFeaturesQuestionType(enum.StrEnum):
    UNKNOWN = "UNKNOWN"
    ENTITY = "ENTITY"
    NAVBOOST = "NAVBOOST"
    GLUE_WEBANS = "GLUE_WEBANS"
    INSTANT_NAVBOOST = "INSTANT_NAVBOOST"

    def visit(
        self,
        unknown: typing.Callable[[], T_Result],
        entity: typing.Callable[[], T_Result],
        navboost: typing.Callable[[], T_Result],
        glue_webans: typing.Callable[[], T_Result],
        instant_navboost: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is VideoContentSearchQnaAnchorFeaturesQuestionType.UNKNOWN:
            return unknown()
        if self is VideoContentSearchQnaAnchorFeaturesQuestionType.ENTITY:
            return entity()
        if self is VideoContentSearchQnaAnchorFeaturesQuestionType.NAVBOOST:
            return navboost()
        if self is VideoContentSearchQnaAnchorFeaturesQuestionType.GLUE_WEBANS:
            return glue_webans()
        if self is VideoContentSearchQnaAnchorFeaturesQuestionType.INSTANT_NAVBOOST:
            return instant_navboost()
