

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class TriggerTypeEnum(enum.StrEnum):
    """
    * `ON_ENTER` - Trigger when flag enters stage
    * `WAIT_FOR` - Trigger after waiting for x amount of time
    """

    ON_ENTER = "ON_ENTER"
    WAIT_FOR = "WAIT_FOR"

    def visit(self, on_enter: typing.Callable[[], T_Result], wait_for: typing.Callable[[], T_Result]) -> T_Result:
        if self is TriggerTypeEnum.ON_ENTER:
            return on_enter()
        if self is TriggerTypeEnum.WAIT_FOR:
            return wait_for()
