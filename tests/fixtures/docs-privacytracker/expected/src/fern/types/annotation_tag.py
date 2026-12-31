

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class AnnotationTag(enum.StrEnum):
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
        if self is AnnotationTag.CONCERN:
            return concern()
        if self is AnnotationTag.POSITIVE:
            return positive()
        if self is AnnotationTag.FOLLOW_UP:
            return follow_up()
        if self is AnnotationTag.OTHER:
            return other()
