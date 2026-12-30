

import typing

from ...core import enum

T_Result = typing.TypeVar("T_Result")


class GetProjectsProjectidWordlistsTypeRequestType(enum.StrEnum):
    GOOD = "good"
    BAD = "bad"

    def visit(self, good: typing.Callable[[], T_Result], bad: typing.Callable[[], T_Result]) -> T_Result:
        if self is GetProjectsProjectidWordlistsTypeRequestType.GOOD:
            return good()
        if self is GetProjectsProjectidWordlistsTypeRequestType.BAD:
            return bad()
