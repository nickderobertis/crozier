

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class GoogleAssistantEmbeddedV1FitnessActivityState(enum.StrEnum):
    """
    The current state of this activity.
    """

    STATE_UNSPECIFIED = "STATE_UNSPECIFIED"
    ACTIVE = "ACTIVE"
    PAUSED = "PAUSED"

    def visit(
        self,
        state_unspecified: typing.Callable[[], T_Result],
        active: typing.Callable[[], T_Result],
        paused: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is GoogleAssistantEmbeddedV1FitnessActivityState.STATE_UNSPECIFIED:
            return state_unspecified()
        if self is GoogleAssistantEmbeddedV1FitnessActivityState.ACTIVE:
            return active()
        if self is GoogleAssistantEmbeddedV1FitnessActivityState.PAUSED:
            return paused()
