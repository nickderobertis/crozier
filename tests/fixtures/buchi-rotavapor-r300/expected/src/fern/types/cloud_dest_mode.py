

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class CloudDestMode(enum.StrEnum):
    """
    Type of program.
    """

    FULL_CONTROL = "fullControl"
    END_DETECTION = "endDetection"

    def visit(
        self, full_control: typing.Callable[[], T_Result], end_detection: typing.Callable[[], T_Result]
    ) -> T_Result:
        if self is CloudDestMode.FULL_CONTROL:
            return full_control()
        if self is CloudDestMode.END_DETECTION:
            return end_detection()
