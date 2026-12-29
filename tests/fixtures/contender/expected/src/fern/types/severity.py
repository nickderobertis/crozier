

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class Severity(enum.StrEnum):
    INFO = "info"
    MINOR = "minor"
    MAJOR = "major"

    def visit(
        self,
        info: typing.Callable[[], T_Result],
        minor: typing.Callable[[], T_Result],
        major: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is Severity.INFO:
            return info()
        if self is Severity.MINOR:
            return minor()
        if self is Severity.MAJOR:
            return major()
