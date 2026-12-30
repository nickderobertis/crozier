

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class PolicyStatusProjectionInStep(enum.StrEnum):
    YES = "yes"
    NO = "no"
    UNKNOWN = "unknown"

    def visit(
        self,
        yes: typing.Callable[[], T_Result],
        no: typing.Callable[[], T_Result],
        unknown: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is PolicyStatusProjectionInStep.YES:
            return yes()
        if self is PolicyStatusProjectionInStep.NO:
            return no()
        if self is PolicyStatusProjectionInStep.UNKNOWN:
            return unknown()
