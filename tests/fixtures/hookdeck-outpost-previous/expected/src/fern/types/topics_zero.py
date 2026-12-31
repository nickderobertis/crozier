

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class TopicsZero(enum.StrEnum):
    ALL = "*"

    def visit(self, all_: typing.Callable[[], T_Result]) -> T_Result:
        if self is TopicsZero.ALL:
            return all_()
