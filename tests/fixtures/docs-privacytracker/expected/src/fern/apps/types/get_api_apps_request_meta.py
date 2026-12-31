

import typing

from ...core import enum

T_Result = typing.TypeVar("T_Result")


class GetApiAppsRequestMeta(enum.StrEnum):
    GRID = "grid"

    def visit(self, grid: typing.Callable[[], T_Result]) -> T_Result:
        if self is GetApiAppsRequestMeta.GRID:
            return grid()
