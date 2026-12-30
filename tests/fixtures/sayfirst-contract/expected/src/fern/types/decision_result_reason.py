

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class DecisionResultReason(enum.StrEnum):
    POLICY_ALLOWS = "policy_allows"
    POLICY_DENIES = "policy_denies"
    POLICY_ABSENT = "policy_absent"
    POLICY_REQUIRES_REVIEW = "policy_requires_review"
    CAPABILITY_UNKNOWN = "capability_unknown"
    APPROVAL_GRANTED = "approval_granted"
    APPROVAL_REJECTED = "approval_rejected"

    def visit(
        self,
        policy_allows: typing.Callable[[], T_Result],
        policy_denies: typing.Callable[[], T_Result],
        policy_absent: typing.Callable[[], T_Result],
        policy_requires_review: typing.Callable[[], T_Result],
        capability_unknown: typing.Callable[[], T_Result],
        approval_granted: typing.Callable[[], T_Result],
        approval_rejected: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is DecisionResultReason.POLICY_ALLOWS:
            return policy_allows()
        if self is DecisionResultReason.POLICY_DENIES:
            return policy_denies()
        if self is DecisionResultReason.POLICY_ABSENT:
            return policy_absent()
        if self is DecisionResultReason.POLICY_REQUIRES_REVIEW:
            return policy_requires_review()
        if self is DecisionResultReason.CAPABILITY_UNKNOWN:
            return capability_unknown()
        if self is DecisionResultReason.APPROVAL_GRANTED:
            return approval_granted()
        if self is DecisionResultReason.APPROVAL_REJECTED:
            return approval_rejected()
