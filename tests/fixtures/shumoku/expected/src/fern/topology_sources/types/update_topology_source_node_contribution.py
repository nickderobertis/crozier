

import typing

from ...core import enum

T_Result = typing.TypeVar("T_Result")


class UpdateTopologySourceNodeContribution(enum.StrEnum):
    SCOOP = "scoop"
    ANCHOR = "anchor"

    def visit(self, scoop: typing.Callable[[], T_Result], anchor: typing.Callable[[], T_Result]) -> T_Result:
        if self is UpdateTopologySourceNodeContribution.SCOOP:
            return scoop()
        if self is UpdateTopologySourceNodeContribution.ANCHOR:
            return anchor()
