

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class RunnerLabelType(enum.StrEnum):
    READ_ONLY = "read-only"
    CUSTOM = "custom"

    def visit(self, read_only: typing.Callable[[], T_Result], custom: typing.Callable[[], T_Result]) -> T_Result:
        if self is RunnerLabelType.READ_ONLY:
            return read_only()
        if self is RunnerLabelType.CUSTOM:
            return custom()
