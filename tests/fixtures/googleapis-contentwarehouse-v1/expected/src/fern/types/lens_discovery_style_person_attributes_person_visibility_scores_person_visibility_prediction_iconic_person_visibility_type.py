

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class LensDiscoveryStylePersonAttributesPersonVisibilityScoresPersonVisibilityPredictionIconicPersonVisibilityType(
    enum.StrEnum
):
    """
    Classification of how much of the body of the most iconic person in the image is visible.
    """

    PERSON_VISIBILITY_UNKNOWN = "PERSON_VISIBILITY_UNKNOWN"
    PERSON_VISIBILITY_HEAD_AND_SHOULDERS_ONLY = "PERSON_VISIBILITY_HEAD_AND_SHOULDERS_ONLY"
    PERSON_VISIBILITY_HALF_LENGTH = "PERSON_VISIBILITY_HALF_LENGTH"
    PERSON_VISIBILITY_THREE_QUARTER_LENGTH = "PERSON_VISIBILITY_THREE_QUARTER_LENGTH"
    PERSON_VISIBILITY_FULL_LENGTH = "PERSON_VISIBILITY_FULL_LENGTH"

    def visit(
        self,
        person_visibility_unknown: typing.Callable[[], T_Result],
        person_visibility_head_and_shoulders_only: typing.Callable[[], T_Result],
        person_visibility_half_length: typing.Callable[[], T_Result],
        person_visibility_three_quarter_length: typing.Callable[[], T_Result],
        person_visibility_full_length: typing.Callable[[], T_Result],
    ) -> T_Result:
        if (
            self
            is LensDiscoveryStylePersonAttributesPersonVisibilityScoresPersonVisibilityPredictionIconicPersonVisibilityType.PERSON_VISIBILITY_UNKNOWN
        ):
            return person_visibility_unknown()
        if (
            self
            is LensDiscoveryStylePersonAttributesPersonVisibilityScoresPersonVisibilityPredictionIconicPersonVisibilityType.PERSON_VISIBILITY_HEAD_AND_SHOULDERS_ONLY
        ):
            return person_visibility_head_and_shoulders_only()
        if (
            self
            is LensDiscoveryStylePersonAttributesPersonVisibilityScoresPersonVisibilityPredictionIconicPersonVisibilityType.PERSON_VISIBILITY_HALF_LENGTH
        ):
            return person_visibility_half_length()
        if (
            self
            is LensDiscoveryStylePersonAttributesPersonVisibilityScoresPersonVisibilityPredictionIconicPersonVisibilityType.PERSON_VISIBILITY_THREE_QUARTER_LENGTH
        ):
            return person_visibility_three_quarter_length()
        if (
            self
            is LensDiscoveryStylePersonAttributesPersonVisibilityScoresPersonVisibilityPredictionIconicPersonVisibilityType.PERSON_VISIBILITY_FULL_LENGTH
        ):
            return person_visibility_full_length()
