

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class ConversionResultConvertedType(enum.StrEnum):
    ONE_RM = "ONE_RM"
    TRAINING_MAX = "TRAINING_MAX"

    def visit(self, one_rm: typing.Callable[[], T_Result], training_max: typing.Callable[[], T_Result]) -> T_Result:
        if self is ConversionResultConvertedType.ONE_RM:
            return one_rm()
        if self is ConversionResultConvertedType.TRAINING_MAX:
            return training_max()
