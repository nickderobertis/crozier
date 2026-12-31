

import typing

from ...core import enum

T_Result = typing.TypeVar("T_Result")


class NormHeaderInputNormTypeItem(enum.StrEnum):
    """
    The norm type
    """

    NATIONAL_NORM = "NATIONAL_NORM"
    OTHER_NORM = "OTHER_NORM"

    def visit(
        self, national_norm: typing.Callable[[], T_Result], other_norm: typing.Callable[[], T_Result]
    ) -> T_Result:
        if self is NormHeaderInputNormTypeItem.NATIONAL_NORM:
            return national_norm()
        if self is NormHeaderInputNormTypeItem.OTHER_NORM:
            return other_norm()
