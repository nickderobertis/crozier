

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class ContextOnboardingStatus(enum.StrEnum):
    UNASSESSED = "unassessed"
    ELIGIBLE = "eligible"
    DISMISSED = "dismissed"
    COMPLETED = "completed"
    INELIGIBLE = "ineligible"

    def visit(
        self,
        unassessed: typing.Callable[[], T_Result],
        eligible: typing.Callable[[], T_Result],
        dismissed: typing.Callable[[], T_Result],
        completed: typing.Callable[[], T_Result],
        ineligible: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is ContextOnboardingStatus.UNASSESSED:
            return unassessed()
        if self is ContextOnboardingStatus.ELIGIBLE:
            return eligible()
        if self is ContextOnboardingStatus.DISMISSED:
            return dismissed()
        if self is ContextOnboardingStatus.COMPLETED:
            return completed()
        if self is ContextOnboardingStatus.INELIGIBLE:
            return ineligible()
