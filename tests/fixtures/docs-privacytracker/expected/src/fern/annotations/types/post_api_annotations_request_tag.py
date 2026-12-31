

import typing

from ...core import enum

T_Result = typing.TypeVar("T_Result")


class PostApiAnnotationsRequestTag(enum.StrEnum):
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
        if self is PostApiAnnotationsRequestTag.CONCERN:
            return concern()
        if self is PostApiAnnotationsRequestTag.POSITIVE:
            return positive()
        if self is PostApiAnnotationsRequestTag.FOLLOW_UP:
            return follow_up()
        if self is PostApiAnnotationsRequestTag.OTHER:
            return other()
