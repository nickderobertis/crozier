

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class RfConditionsVersion(enum.StrEnum):
    RF_CONDITIONS_V1 = "rf-conditions-v1"

    def visit(self, rf_conditions_v1: typing.Callable[[], T_Result]) -> T_Result:
        if self is RfConditionsVersion.RF_CONDITIONS_V1:
            return rf_conditions_v1()
