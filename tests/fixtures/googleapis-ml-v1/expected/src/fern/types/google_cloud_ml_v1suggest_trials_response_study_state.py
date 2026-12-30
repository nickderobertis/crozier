

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class GoogleCloudMlV1SuggestTrialsResponseStudyState(enum.StrEnum):
    """
    The state of the study.
    """

    STATE_UNSPECIFIED = "STATE_UNSPECIFIED"
    ACTIVE = "ACTIVE"
    INACTIVE = "INACTIVE"
    COMPLETED = "COMPLETED"

    def visit(
        self,
        state_unspecified: typing.Callable[[], T_Result],
        active: typing.Callable[[], T_Result],
        inactive: typing.Callable[[], T_Result],
        completed: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is GoogleCloudMlV1SuggestTrialsResponseStudyState.STATE_UNSPECIFIED:
            return state_unspecified()
        if self is GoogleCloudMlV1SuggestTrialsResponseStudyState.ACTIVE:
            return active()
        if self is GoogleCloudMlV1SuggestTrialsResponseStudyState.INACTIVE:
            return inactive()
        if self is GoogleCloudMlV1SuggestTrialsResponseStudyState.COMPLETED:
            return completed()
