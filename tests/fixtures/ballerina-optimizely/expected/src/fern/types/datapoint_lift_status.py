

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class DatapointLiftStatus(enum.StrEnum):
    """
    Indicates whether a variation is doing better/worse than the baseline after taking the metric's winning direction into account.
    """

    EQUAL = "equal"
    BETTER = "better"
    WORSE = "worse"

    def visit(
        self,
        equal: typing.Callable[[], T_Result],
        better: typing.Callable[[], T_Result],
        worse: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is DatapointLiftStatus.EQUAL:
            return equal()
        if self is DatapointLiftStatus.BETTER:
            return better()
        if self is DatapointLiftStatus.WORSE:
            return worse()
