

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class ErrorTaxonomyEntryStage(enum.StrEnum):
    VALIDATE = "validate"
    INVOKE = "invoke"
    STREAM = "stream"
    OBSERVE = "observe"

    def visit(
        self,
        validate: typing.Callable[[], T_Result],
        invoke: typing.Callable[[], T_Result],
        stream: typing.Callable[[], T_Result],
        observe: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is ErrorTaxonomyEntryStage.VALIDATE:
            return validate()
        if self is ErrorTaxonomyEntryStage.INVOKE:
            return invoke()
        if self is ErrorTaxonomyEntryStage.STREAM:
            return stream()
        if self is ErrorTaxonomyEntryStage.OBSERVE:
            return observe()
