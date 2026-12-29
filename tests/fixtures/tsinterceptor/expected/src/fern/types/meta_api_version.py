

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class MetaApiVersion(enum.StrEnum):
    ONE0 = "1.0"

    def visit(self, one0: typing.Callable[[], T_Result]) -> T_Result:
        if self is MetaApiVersion.ONE0:
            return one0()
