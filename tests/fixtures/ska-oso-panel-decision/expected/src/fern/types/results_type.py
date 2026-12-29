

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class ResultsType(enum.StrEnum):
    INTEGRATION_TIME = "integration_time"
    SENSITIVITY = "sensitivity"

    def visit(
        self, integration_time: typing.Callable[[], T_Result], sensitivity: typing.Callable[[], T_Result]
    ) -> T_Result:
        if self is ResultsType.INTEGRATION_TIME:
            return integration_time()
        if self is ResultsType.SENSITIVITY:
            return sensitivity()
