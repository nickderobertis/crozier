

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class GetApiV1HiveAiModelsRequestEnabled(enum.StrEnum):
    FALSE = "false"

    def visit(self, false: typing.Callable[[], T_Result]) -> T_Result:
        if self is GetApiV1HiveAiModelsRequestEnabled.FALSE:
            return false()
