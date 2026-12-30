

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class PlaygroundEventOutputPropertiesState(enum.StrEnum):
    PARTIAL = "partial"
    COMPLETE = "complete"

    def visit(self, partial: typing.Callable[[], T_Result], complete: typing.Callable[[], T_Result]) -> T_Result:
        if self is PlaygroundEventOutputPropertiesState.PARTIAL:
            return partial()
        if self is PlaygroundEventOutputPropertiesState.COMPLETE:
            return complete()
