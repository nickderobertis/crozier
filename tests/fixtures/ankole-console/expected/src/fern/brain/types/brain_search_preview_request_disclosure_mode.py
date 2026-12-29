

import typing

from ...core import enum

T_Result = typing.TypeVar("T_Result")


class BrainSearchPreviewRequestDisclosureMode(enum.StrEnum):
    STRICT = "strict"
    RELAXED = "relaxed"

    def visit(self, strict: typing.Callable[[], T_Result], relaxed: typing.Callable[[], T_Result]) -> T_Result:
        if self is BrainSearchPreviewRequestDisclosureMode.STRICT:
            return strict()
        if self is BrainSearchPreviewRequestDisclosureMode.RELAXED:
            return relaxed()
