

import typing

from ...core import enum

T_Result = typing.TypeVar("T_Result")


class PutApiV2RobotCapabilitiesBasicControlCapabilityRequestAction(enum.StrEnum):
    """
    Robot action to perform
    """

    START = "start"
    STOP = "stop"
    PAUSE = "pause"
    HOME = "home"

    def visit(
        self,
        start: typing.Callable[[], T_Result],
        stop: typing.Callable[[], T_Result],
        pause: typing.Callable[[], T_Result],
        home: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is PutApiV2RobotCapabilitiesBasicControlCapabilityRequestAction.START:
            return start()
        if self is PutApiV2RobotCapabilitiesBasicControlCapabilityRequestAction.STOP:
            return stop()
        if self is PutApiV2RobotCapabilitiesBasicControlCapabilityRequestAction.PAUSE:
            return pause()
        if self is PutApiV2RobotCapabilitiesBasicControlCapabilityRequestAction.HOME:
            return home()
