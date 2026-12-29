

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class ReleaseType(enum.StrEnum):
    MAJOR = "major"
    PREMAJOR = "premajor"
    MINOR = "minor"
    PREMINOR = "preminor"
    PATCH = "patch"
    PREPATCH = "prepatch"
    PRERELEASE = "prerelease"

    def visit(
        self,
        major: typing.Callable[[], T_Result],
        premajor: typing.Callable[[], T_Result],
        minor: typing.Callable[[], T_Result],
        preminor: typing.Callable[[], T_Result],
        patch: typing.Callable[[], T_Result],
        prepatch: typing.Callable[[], T_Result],
        prerelease: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is ReleaseType.MAJOR:
            return major()
        if self is ReleaseType.PREMAJOR:
            return premajor()
        if self is ReleaseType.MINOR:
            return minor()
        if self is ReleaseType.PREMINOR:
            return preminor()
        if self is ReleaseType.PATCH:
            return patch()
        if self is ReleaseType.PREPATCH:
            return prepatch()
        if self is ReleaseType.PRERELEASE:
            return prerelease()
