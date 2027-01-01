

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class TopologyDisplaySettingsSplineMode(enum.StrEnum):
    SLOPPY = "sloppy"
    CONSERVATIVE = "conservative"
    CONSERVATIVE_SOFT = "conservative_soft"

    def visit(
        self,
        sloppy: typing.Callable[[], T_Result],
        conservative: typing.Callable[[], T_Result],
        conservative_soft: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is TopologyDisplaySettingsSplineMode.SLOPPY:
            return sloppy()
        if self is TopologyDisplaySettingsSplineMode.CONSERVATIVE:
            return conservative()
        if self is TopologyDisplaySettingsSplineMode.CONSERVATIVE_SOFT:
            return conservative_soft()
