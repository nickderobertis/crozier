

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class QueryInterpretationInterpretationType(enum.StrEnum):
    NONE = "NONE"
    BLEND = "BLEND"
    REPLACE = "REPLACE"

    def visit(
        self,
        none: typing.Callable[[], T_Result],
        blend: typing.Callable[[], T_Result],
        replace: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is QueryInterpretationInterpretationType.NONE:
            return none()
        if self is QueryInterpretationInterpretationType.BLEND:
            return blend()
        if self is QueryInterpretationInterpretationType.REPLACE:
            return replace()
