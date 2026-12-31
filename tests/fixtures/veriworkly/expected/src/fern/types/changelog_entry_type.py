

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class ChangelogEntryType(enum.StrEnum):
    MAJOR = "major"
    MINOR = "minor"
    PATCH = "patch"

    def visit(
        self,
        major: typing.Callable[[], T_Result],
        minor: typing.Callable[[], T_Result],
        patch: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is ChangelogEntryType.MAJOR:
            return major()
        if self is ChangelogEntryType.MINOR:
            return minor()
        if self is ChangelogEntryType.PATCH:
            return patch()
