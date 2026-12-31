

import typing

from ...core import enum

T_Result = typing.TypeVar("T_Result")


class GetApiAppsRequestView(enum.StrEnum):
    GROUPED = "grouped"

    def visit(self, grouped: typing.Callable[[], T_Result]) -> T_Result:
        if self is GetApiAppsRequestView.GROUPED:
            return grouped()
