

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class RemoveKeywordsSettingsMatchType(enum.StrEnum):
    CONTAINS = "CONTAINS"
    EQUALS = "EQUALS"

    def visit(self, contains: typing.Callable[[], T_Result], equals: typing.Callable[[], T_Result]) -> T_Result:
        if self is RemoveKeywordsSettingsMatchType.CONTAINS:
            return contains()
        if self is RemoveKeywordsSettingsMatchType.EQUALS:
            return equals()
