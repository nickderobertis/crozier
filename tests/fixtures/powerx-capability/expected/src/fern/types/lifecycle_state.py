

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class LifecycleState(enum.StrEnum):
    DRAFT = "draft"
    PUBLISHED = "published"
    DEPRECATED = "deprecated"

    def visit(
        self,
        draft: typing.Callable[[], T_Result],
        published: typing.Callable[[], T_Result],
        deprecated: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is LifecycleState.DRAFT:
            return draft()
        if self is LifecycleState.PUBLISHED:
            return published()
        if self is LifecycleState.DEPRECATED:
            return deprecated()
