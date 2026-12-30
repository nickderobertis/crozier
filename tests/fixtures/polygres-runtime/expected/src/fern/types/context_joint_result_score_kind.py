

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class ContextJointResultScoreKind(enum.StrEnum):
    JOINT_WEIGHTED_RRF = "joint_weighted_rrf"

    def visit(self, joint_weighted_rrf: typing.Callable[[], T_Result]) -> T_Result:
        if self is ContextJointResultScoreKind.JOINT_WEIGHTED_RRF:
            return joint_weighted_rrf()
