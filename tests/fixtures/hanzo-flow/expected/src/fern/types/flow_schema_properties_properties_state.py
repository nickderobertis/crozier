

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class FlowSchemaPropertiesPropertiesState(enum.StrEnum):
    PARTIAL = "partial"
    COMPLETE = "complete"

    def visit(self, partial: typing.Callable[[], T_Result], complete: typing.Callable[[], T_Result]) -> T_Result:
        if self is FlowSchemaPropertiesPropertiesState.PARTIAL:
            return partial()
        if self is FlowSchemaPropertiesPropertiesState.COMPLETE:
            return complete()
