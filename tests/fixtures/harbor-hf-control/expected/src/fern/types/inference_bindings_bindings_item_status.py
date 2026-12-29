

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class InferenceBindingsBindingsItemStatus(enum.StrEnum):
    CONFIGURED = "configured"
    MISSING = "missing"
    DISABLED = "disabled"

    def visit(
        self,
        configured: typing.Callable[[], T_Result],
        missing: typing.Callable[[], T_Result],
        disabled: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is InferenceBindingsBindingsItemStatus.CONFIGURED:
            return configured()
        if self is InferenceBindingsBindingsItemStatus.MISSING:
            return missing()
        if self is InferenceBindingsBindingsItemStatus.DISABLED:
            return disabled()
