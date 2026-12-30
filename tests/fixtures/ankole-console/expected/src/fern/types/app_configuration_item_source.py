

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class AppConfigurationItemSource(enum.StrEnum):
    DEFAULT = "default"
    GLOBAL = "global"
    MISSING = "missing"
    PATTERN = "pattern"
    ERROR = "error"

    def visit(
        self,
        default: typing.Callable[[], T_Result],
        global_: typing.Callable[[], T_Result],
        missing: typing.Callable[[], T_Result],
        pattern: typing.Callable[[], T_Result],
        error: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is AppConfigurationItemSource.DEFAULT:
            return default()
        if self is AppConfigurationItemSource.GLOBAL:
            return global_()
        if self is AppConfigurationItemSource.MISSING:
            return missing()
        if self is AppConfigurationItemSource.PATTERN:
            return pattern()
        if self is AppConfigurationItemSource.ERROR:
            return error()
