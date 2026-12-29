

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class CqMode(enum.StrEnum):
    """
    CQ mode
    """

    AUTO = "auto"
    CQP = "cqp"
    ICQ = "icq"

    def visit(
        self,
        auto: typing.Callable[[], T_Result],
        cqp: typing.Callable[[], T_Result],
        icq: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is CqMode.AUTO:
            return auto()
        if self is CqMode.CQP:
            return cqp()
        if self is CqMode.ICQ:
            return icq()
