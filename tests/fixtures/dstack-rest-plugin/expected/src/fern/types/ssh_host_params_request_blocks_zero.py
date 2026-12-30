

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class SshHostParamsRequestBlocksZero(enum.StrEnum):
    AUTO = "auto"

    def visit(self, auto: typing.Callable[[], T_Result]) -> T_Result:
        if self is SshHostParamsRequestBlocksZero.AUTO:
            return auto()
