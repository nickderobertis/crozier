

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class PointingCorrection(enum.StrEnum):
    """
    Operation to apply to the pointing correction model.

    MAINTAIN: continue applying the current pointing correction model
    UPDATE: wait for (if necessary) and apply new pointing calibration solution
    RESET: reset the applied pointing correction to the pointing model defaults
    """

    MAINTAIN = "MAINTAIN"
    UPDATE = "UPDATE"
    RESET = "RESET"

    def visit(
        self,
        maintain: typing.Callable[[], T_Result],
        update: typing.Callable[[], T_Result],
        reset: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is PointingCorrection.MAINTAIN:
            return maintain()
        if self is PointingCorrection.UPDATE:
            return update()
        if self is PointingCorrection.RESET:
            return reset()
