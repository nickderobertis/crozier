

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class GoogleCloudMlV1TrialState(enum.StrEnum):
    """
    The detailed state of a trial.
    """

    STATE_UNSPECIFIED = "STATE_UNSPECIFIED"
    REQUESTED = "REQUESTED"
    ACTIVE = "ACTIVE"
    COMPLETED = "COMPLETED"
    STOPPING = "STOPPING"

    def visit(
        self,
        state_unspecified: typing.Callable[[], T_Result],
        requested: typing.Callable[[], T_Result],
        active: typing.Callable[[], T_Result],
        completed: typing.Callable[[], T_Result],
        stopping: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is GoogleCloudMlV1TrialState.STATE_UNSPECIFIED:
            return state_unspecified()
        if self is GoogleCloudMlV1TrialState.REQUESTED:
            return requested()
        if self is GoogleCloudMlV1TrialState.ACTIVE:
            return active()
        if self is GoogleCloudMlV1TrialState.COMPLETED:
            return completed()
        if self is GoogleCloudMlV1TrialState.STOPPING:
            return stopping()
