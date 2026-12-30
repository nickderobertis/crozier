

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class DeadLetterPolicy(enum.StrEnum):
    """
    Dead letter policy to use when a task fails.
    """

    NONE = "none"
    SAVE = "save"

    def visit(self, none: typing.Callable[[], T_Result], save: typing.Callable[[], T_Result]) -> T_Result:
        if self is DeadLetterPolicy.NONE:
            return none()
        if self is DeadLetterPolicy.SAVE:
            return save()
