

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class PasskeyStrategy(enum.StrEnum):
    PASSKEY = "passkey"

    def visit(self, passkey: typing.Callable[[], T_Result]) -> T_Result:
        if self is PasskeyStrategy.PASSKEY:
            return passkey()
