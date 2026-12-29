

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class VastAiProfileOptionsType(enum.StrEnum):
    VASTAI = "vastai"

    def visit(self, vastai: typing.Callable[[], T_Result]) -> T_Result:
        if self is VastAiProfileOptionsType.VASTAI:
            return vastai()
