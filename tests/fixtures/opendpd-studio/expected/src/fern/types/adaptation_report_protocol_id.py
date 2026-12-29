

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class AdaptationReportProtocolId(enum.StrEnum):
    CONDITIONS_V1 = "conditions-v1"

    def visit(self, conditions_v1: typing.Callable[[], T_Result]) -> T_Result:
        if self is AdaptationReportProtocolId.CONDITIONS_V1:
            return conditions_v1()
