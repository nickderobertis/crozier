

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class AttributeVersion(enum.StrEnum):
    V2 = "v2"
    V3 = "v3"

    def visit(self, v2: typing.Callable[[], T_Result], v3: typing.Callable[[], T_Result]) -> T_Result:
        if self is AttributeVersion.V2:
            return v2()
        if self is AttributeVersion.V3:
            return v3()
