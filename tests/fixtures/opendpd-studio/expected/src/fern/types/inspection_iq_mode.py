

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class InspectionIqMode(enum.StrEnum):
    SAMPLES = "samples"

    def visit(self, samples: typing.Callable[[], T_Result]) -> T_Result:
        if self is InspectionIqMode.SAMPLES:
            return samples()
