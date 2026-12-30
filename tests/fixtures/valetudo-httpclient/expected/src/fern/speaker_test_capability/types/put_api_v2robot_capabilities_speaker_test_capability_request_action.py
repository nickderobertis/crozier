

import typing

from ...core import enum

T_Result = typing.TypeVar("T_Result")


class PutApiV2RobotCapabilitiesSpeakerTestCapabilityRequestAction(enum.StrEnum):
    PLAY_TEST_SOUND = "play_test_sound"

    def visit(self, play_test_sound: typing.Callable[[], T_Result]) -> T_Result:
        if self is PutApiV2RobotCapabilitiesSpeakerTestCapabilityRequestAction.PLAY_TEST_SOUND:
            return play_test_sound()
