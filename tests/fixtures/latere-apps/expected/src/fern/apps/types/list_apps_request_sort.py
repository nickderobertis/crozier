

import typing

from ...core import enum

T_Result = typing.TypeVar("T_Result")


class ListAppsRequestSort(enum.StrEnum):
    CREATED = "created"
    PUBLISHED = "published"

    def visit(self, created: typing.Callable[[], T_Result], published: typing.Callable[[], T_Result]) -> T_Result:
        if self is ListAppsRequestSort.CREATED:
            return created()
        if self is ListAppsRequestSort.PUBLISHED:
            return published()
