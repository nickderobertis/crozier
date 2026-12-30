

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class ContextSourceClassification(enum.StrEnum):
    READY_TO_CONFIGURE = "ready_to_configure"
    NEEDS_SETUP = "needs_setup"
    UNSUPPORTED = "unsupported"
    VECTOR_SOURCE = "vector_source"

    def visit(
        self,
        ready_to_configure: typing.Callable[[], T_Result],
        needs_setup: typing.Callable[[], T_Result],
        unsupported: typing.Callable[[], T_Result],
        vector_source: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is ContextSourceClassification.READY_TO_CONFIGURE:
            return ready_to_configure()
        if self is ContextSourceClassification.NEEDS_SETUP:
            return needs_setup()
        if self is ContextSourceClassification.UNSUPPORTED:
            return unsupported()
        if self is ContextSourceClassification.VECTOR_SOURCE:
            return vector_source()
