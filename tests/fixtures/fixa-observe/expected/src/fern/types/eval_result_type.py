

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class EvalResultType(enum.StrEnum):
    """
    Type of evaluation result
    """

    MANUAL = "manual"
    AUTO = "auto"

    def visit(self, manual: typing.Callable[[], T_Result], auto: typing.Callable[[], T_Result]) -> T_Result:
        if self is EvalResultType.MANUAL:
            return manual()
        if self is EvalResultType.AUTO:
            return auto()
