

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class ExtractAgentCustomConfiguration(enum.StrEnum):
    DEFAULT = "default"

    def visit(self, default: typing.Callable[[], T_Result]) -> T_Result:
        if self is ExtractAgentCustomConfiguration.DEFAULT:
            return default()
