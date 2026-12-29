

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class AuthorizedAudioDeviceDirection(enum.StrEnum):
    INPUT = "input"
    OUTPUT = "output"

    def visit(self, input: typing.Callable[[], T_Result], output: typing.Callable[[], T_Result]) -> T_Result:
        if self is AuthorizedAudioDeviceDirection.INPUT:
            return input()
        if self is AuthorizedAudioDeviceDirection.OUTPUT:
            return output()
