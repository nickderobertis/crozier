

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class YoutubeDistillerModelScoreClassifier(enum.StrEnum):
    """
    The classifier trained with tensor flow.
    """

    UNKNOWN = "UNKNOWN"
    OFFENSIVE_NON_POLICY = "OFFENSIVE_NON_POLICY"
    OFFENSIVE_YT_POLICY = "OFFENSIVE_YT_POLICY"
    COMMERCIAL_INTENT = "COMMERCIAL_INTENT"

    def visit(
        self,
        unknown: typing.Callable[[], T_Result],
        offensive_non_policy: typing.Callable[[], T_Result],
        offensive_yt_policy: typing.Callable[[], T_Result],
        commercial_intent: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is YoutubeDistillerModelScoreClassifier.UNKNOWN:
            return unknown()
        if self is YoutubeDistillerModelScoreClassifier.OFFENSIVE_NON_POLICY:
            return offensive_non_policy()
        if self is YoutubeDistillerModelScoreClassifier.OFFENSIVE_YT_POLICY:
            return offensive_yt_policy()
        if self is YoutubeDistillerModelScoreClassifier.COMMERCIAL_INTENT:
            return commercial_intent()
