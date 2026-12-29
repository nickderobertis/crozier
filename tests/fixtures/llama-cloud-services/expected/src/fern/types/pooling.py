

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class Pooling(enum.StrEnum):
    """
    Enum of possible pooling choices with pooling behaviors.
    """

    CLS = "cls"
    MEAN = "mean"
    LAST = "last"

    def visit(
        self,
        cls: typing.Callable[[], T_Result],
        mean: typing.Callable[[], T_Result],
        last: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is Pooling.CLS:
            return cls()
        if self is Pooling.MEAN:
            return mean()
        if self is Pooling.LAST:
            return last()
