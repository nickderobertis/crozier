

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class AppConfigurationItemKind(enum.StrEnum):
    EXACT = "exact"
    PATTERN = "pattern"
    PATTERN_CONCRETE = "pattern_concrete"

    def visit(
        self,
        exact: typing.Callable[[], T_Result],
        pattern: typing.Callable[[], T_Result],
        pattern_concrete: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is AppConfigurationItemKind.EXACT:
            return exact()
        if self is AppConfigurationItemKind.PATTERN:
            return pattern()
        if self is AppConfigurationItemKind.PATTERN_CONCRETE:
            return pattern_concrete()
