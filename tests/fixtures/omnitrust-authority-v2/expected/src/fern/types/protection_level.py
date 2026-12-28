

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class ProtectionLevel(enum.StrEnum):
    NONE = "none"
    ENCRYPTED = "encrypted"

    def visit(self, none: typing.Callable[[], T_Result], encrypted: typing.Callable[[], T_Result]) -> T_Result:
        if self is ProtectionLevel.NONE:
            return none()
        if self is ProtectionLevel.ENCRYPTED:
            return encrypted()
