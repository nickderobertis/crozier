

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class AppConfigurationItemScope(enum.StrEnum):
    SCOPED = "scoped"
    GLOBAL = "global"

    def visit(self, scoped: typing.Callable[[], T_Result], global_: typing.Callable[[], T_Result]) -> T_Result:
        if self is AppConfigurationItemScope.SCOPED:
            return scoped()
        if self is AppConfigurationItemScope.GLOBAL:
            return global_()
