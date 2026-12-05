

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class FineTuneMethodType(enum.StrEnum):
    """
    The type of method. Is either `supervised` or `dpo`.
    """

    SUPERVISED = "supervised"
    DPO = "dpo"

    def visit(self, supervised: typing.Callable[[], T_Result], dpo: typing.Callable[[], T_Result]) -> T_Result:
        if self is FineTuneMethodType.SUPERVISED:
            return supervised()
        if self is FineTuneMethodType.DPO:
            return dpo()
