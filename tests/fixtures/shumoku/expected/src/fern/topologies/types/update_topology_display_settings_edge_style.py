

import typing

from ...core import enum

T_Result = typing.TypeVar("T_Result")


class UpdateTopologyDisplaySettingsEdgeStyle(enum.StrEnum):
    POLYLINE = "polyline"
    ORTHOGONAL = "orthogonal"
    SPLINES = "splines"
    STRAIGHT = "straight"

    def visit(
        self,
        polyline: typing.Callable[[], T_Result],
        orthogonal: typing.Callable[[], T_Result],
        splines: typing.Callable[[], T_Result],
        straight: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is UpdateTopologyDisplaySettingsEdgeStyle.POLYLINE:
            return polyline()
        if self is UpdateTopologyDisplaySettingsEdgeStyle.ORTHOGONAL:
            return orthogonal()
        if self is UpdateTopologyDisplaySettingsEdgeStyle.SPLINES:
            return splines()
        if self is UpdateTopologyDisplaySettingsEdgeStyle.STRAIGHT:
            return straight()
