

import typing

from ...core import enum

T_Result = typing.TypeVar("T_Result")


class GetChangelogEntriesRequestType(enum.StrEnum):
    MAJOR = "major"
    MINOR = "minor"
    PATCH = "patch"

    def visit(
        self,
        major: typing.Callable[[], T_Result],
        minor: typing.Callable[[], T_Result],
        patch: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is GetChangelogEntriesRequestType.MAJOR:
            return major()
        if self is GetChangelogEntriesRequestType.MINOR:
            return minor()
        if self is GetChangelogEntriesRequestType.PATCH:
            return patch()
