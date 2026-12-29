

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class GeneratorConfigPilotMode(enum.StrEnum):
    COMB = "comb"
    EXPLICIT = "explicit"
    NONE = "none"

    def visit(
        self,
        comb: typing.Callable[[], T_Result],
        explicit: typing.Callable[[], T_Result],
        none: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is GeneratorConfigPilotMode.COMB:
            return comb()
        if self is GeneratorConfigPilotMode.EXPLICIT:
            return explicit()
        if self is GeneratorConfigPilotMode.NONE:
            return none()
