

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class VehiclePowerChoiceIceCaseEnginePosition(enum.StrEnum):
    """
    Engine position - this demonstrates a leaf alongside a choice.
    This will appear at the same level as the case enrties in the
    final output
    """

    FRONT = "front"
    MID = "mid"
    REAR = "rear"

    def visit(
        self,
        front: typing.Callable[[], T_Result],
        mid: typing.Callable[[], T_Result],
        rear: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is VehiclePowerChoiceIceCaseEnginePosition.FRONT:
            return front()
        if self is VehiclePowerChoiceIceCaseEnginePosition.MID:
            return mid()
        if self is VehiclePowerChoiceIceCaseEnginePosition.REAR:
            return rear()
