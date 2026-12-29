

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class AbuseiamVerdictRestrictionContextType(enum.StrEnum):
    UNKNOWN = "UNKNOWN"
    DESTINATION_STREAM = "DESTINATION_STREAM"

    def visit(
        self, unknown: typing.Callable[[], T_Result], destination_stream: typing.Callable[[], T_Result]
    ) -> T_Result:
        if self is AbuseiamVerdictRestrictionContextType.UNKNOWN:
            return unknown()
        if self is AbuseiamVerdictRestrictionContextType.DESTINATION_STREAM:
            return destination_stream()
