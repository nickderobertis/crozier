

import typing

from ...core import enum

T_Result = typing.TypeVar("T_Result")


class GetLiftMaxesIdConvertRequestToType(enum.StrEnum):
    ONE_RM = "ONE_RM"
    TRAINING_MAX = "TRAINING_MAX"

    def visit(self, one_rm: typing.Callable[[], T_Result], training_max: typing.Callable[[], T_Result]) -> T_Result:
        if self is GetLiftMaxesIdConvertRequestToType.ONE_RM:
            return one_rm()
        if self is GetLiftMaxesIdConvertRequestToType.TRAINING_MAX:
            return training_max()
