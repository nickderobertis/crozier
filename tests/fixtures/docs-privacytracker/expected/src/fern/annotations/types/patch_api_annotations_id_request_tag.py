

import typing

from ...core import enum

T_Result = typing.TypeVar("T_Result")


class PatchApiAnnotationsIdRequestTag(enum.StrEnum):
    CONCERN = "concern"
    POSITIVE = "positive"
    FOLLOW_UP = "follow_up"
    OTHER = "other"

    def visit(
        self,
        concern: typing.Callable[[], T_Result],
        positive: typing.Callable[[], T_Result],
        follow_up: typing.Callable[[], T_Result],
        other: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is PatchApiAnnotationsIdRequestTag.CONCERN:
            return concern()
        if self is PatchApiAnnotationsIdRequestTag.POSITIVE:
            return positive()
        if self is PatchApiAnnotationsIdRequestTag.FOLLOW_UP:
            return follow_up()
        if self is PatchApiAnnotationsIdRequestTag.OTHER:
            return other()
