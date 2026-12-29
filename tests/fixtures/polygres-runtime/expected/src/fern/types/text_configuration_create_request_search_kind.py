

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class TextConfigurationCreateRequestSearchKind(enum.StrEnum):
    TSVECTOR = "tsvector"
    FUZZY = "fuzzy"

    def visit(self, tsvector: typing.Callable[[], T_Result], fuzzy: typing.Callable[[], T_Result]) -> T_Result:
        if self is TextConfigurationCreateRequestSearchKind.TSVECTOR:
            return tsvector()
        if self is TextConfigurationCreateRequestSearchKind.FUZZY:
            return fuzzy()
