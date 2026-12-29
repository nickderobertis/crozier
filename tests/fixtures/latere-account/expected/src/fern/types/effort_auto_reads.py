

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class EffortAutoReads(enum.StrEnum):
    """
    How Auto reads a message: `message`, by what it asks, where the installation chose a decision model that reads it; `shape`, by its length, its files and its links.
    """

    MESSAGE = "message"
    SHAPE = "shape"

    def visit(self, message: typing.Callable[[], T_Result], shape: typing.Callable[[], T_Result]) -> T_Result:
        if self is EffortAutoReads.MESSAGE:
            return message()
        if self is EffortAutoReads.SHAPE:
            return shape()
