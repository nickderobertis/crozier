

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class PipelineType(enum.StrEnum):
    """
    Enum for representing the type of a pipeline
    """

    PLAYGROUND = "PLAYGROUND"
    MANAGED = "MANAGED"

    def visit(self, playground: typing.Callable[[], T_Result], managed: typing.Callable[[], T_Result]) -> T_Result:
        if self is PipelineType.PLAYGROUND:
            return playground()
        if self is PipelineType.MANAGED:
            return managed()
