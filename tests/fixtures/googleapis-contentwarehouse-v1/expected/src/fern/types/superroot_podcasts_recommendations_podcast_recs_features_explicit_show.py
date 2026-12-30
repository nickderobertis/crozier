

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class SuperrootPodcastsRecommendationsPodcastRecsFeaturesExplicitShow(enum.StrEnum):
    """
    Whether the show is marked as explicit by the authors
    """

    EXPLICIT_NO = "EXPLICIT_NO"
    EXPLICIT_YES = "EXPLICIT_YES"
    EXPLICIT_CLEAN = "EXPLICIT_CLEAN"

    def visit(
        self,
        explicit_no: typing.Callable[[], T_Result],
        explicit_yes: typing.Callable[[], T_Result],
        explicit_clean: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is SuperrootPodcastsRecommendationsPodcastRecsFeaturesExplicitShow.EXPLICIT_NO:
            return explicit_no()
        if self is SuperrootPodcastsRecommendationsPodcastRecsFeaturesExplicitShow.EXPLICIT_YES:
            return explicit_yes()
        if self is SuperrootPodcastsRecommendationsPodcastRecsFeaturesExplicitShow.EXPLICIT_CLEAN:
            return explicit_clean()
