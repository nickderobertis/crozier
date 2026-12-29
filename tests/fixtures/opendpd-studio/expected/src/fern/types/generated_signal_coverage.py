

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class GeneratedSignalCoverage(enum.StrEnum):
    NUMEROLOGY = "numerology"
    EXPERIMENTAL = "experimental"
    CUSTOM = "custom"

    def visit(
        self,
        numerology: typing.Callable[[], T_Result],
        experimental: typing.Callable[[], T_Result],
        custom: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is GeneratedSignalCoverage.NUMEROLOGY:
            return numerology()
        if self is GeneratedSignalCoverage.EXPERIMENTAL:
            return experimental()
        if self is GeneratedSignalCoverage.CUSTOM:
            return custom()
