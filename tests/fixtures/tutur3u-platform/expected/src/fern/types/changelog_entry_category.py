

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class ChangelogEntryCategory(enum.StrEnum):
    FEATURE = "feature"
    IMPROVEMENT = "improvement"
    BUGFIX = "bugfix"
    BREAKING = "breaking"
    SECURITY = "security"
    PERFORMANCE = "performance"

    def visit(
        self,
        feature: typing.Callable[[], T_Result],
        improvement: typing.Callable[[], T_Result],
        bugfix: typing.Callable[[], T_Result],
        breaking: typing.Callable[[], T_Result],
        security: typing.Callable[[], T_Result],
        performance: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is ChangelogEntryCategory.FEATURE:
            return feature()
        if self is ChangelogEntryCategory.IMPROVEMENT:
            return improvement()
        if self is ChangelogEntryCategory.BUGFIX:
            return bugfix()
        if self is ChangelogEntryCategory.BREAKING:
            return breaking()
        if self is ChangelogEntryCategory.SECURITY:
            return security()
        if self is ChangelogEntryCategory.PERFORMANCE:
            return performance()
