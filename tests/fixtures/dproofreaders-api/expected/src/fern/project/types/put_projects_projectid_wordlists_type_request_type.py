

import typing

from ...core import enum

T_Result = typing.TypeVar("T_Result")


class PutProjectsProjectidWordlistsTypeRequestType(enum.StrEnum):
    GOOD = "good"
    BAD = "bad"

    def visit(self, good: typing.Callable[[], T_Result], bad: typing.Callable[[], T_Result]) -> T_Result:
        if self is PutProjectsProjectidWordlistsTypeRequestType.GOOD:
            return good()
        if self is PutProjectsProjectidWordlistsTypeRequestType.BAD:
            return bad()
