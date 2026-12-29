

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class YoutubeCommentsApiCommentModeratedRestrictionAutoModDecisionEnforcementName(enum.StrEnum):
    """
    Current the enforcement rule depends on live chat write QPS at chat message creation time. Enforce MEDIAN when QPS<=4. Enforce HIGH_RECALL when QPS>4 AND QPS<=10. Enforce ULTRA_HIGH_RECALL when QPS>10.
    """

    UNKNOWN_DECISION_NAME = "UNKNOWN_DECISION_NAME"
    HIGH_RECALL = "HIGH_RECALL"
    MEDIAN = "MEDIAN"
    ULTRA_HIGH_RECALL = "ULTRA_HIGH_RECALL"

    def visit(
        self,
        unknown_decision_name: typing.Callable[[], T_Result],
        high_recall: typing.Callable[[], T_Result],
        median: typing.Callable[[], T_Result],
        ultra_high_recall: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is YoutubeCommentsApiCommentModeratedRestrictionAutoModDecisionEnforcementName.UNKNOWN_DECISION_NAME:
            return unknown_decision_name()
        if self is YoutubeCommentsApiCommentModeratedRestrictionAutoModDecisionEnforcementName.HIGH_RECALL:
            return high_recall()
        if self is YoutubeCommentsApiCommentModeratedRestrictionAutoModDecisionEnforcementName.MEDIAN:
            return median()
        if self is YoutubeCommentsApiCommentModeratedRestrictionAutoModDecisionEnforcementName.ULTRA_HIGH_RECALL:
            return ultra_high_recall()
