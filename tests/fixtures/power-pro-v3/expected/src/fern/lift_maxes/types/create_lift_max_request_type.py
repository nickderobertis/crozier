

import typing

from ...core import enum

T_Result = typing.TypeVar("T_Result")


class CreateLiftMaxRequestType(enum.StrEnum):
    """
    Ignored - always creates ONE_RM. Training Max is auto-calculated at 90%.
    """

    ONE_RM = "ONE_RM"
    TRAINING_MAX = "TRAINING_MAX"

    def visit(self, one_rm: typing.Callable[[], T_Result], training_max: typing.Callable[[], T_Result]) -> T_Result:
        if self is CreateLiftMaxRequestType.ONE_RM:
            return one_rm()
        if self is CreateLiftMaxRequestType.TRAINING_MAX:
            return training_max()
