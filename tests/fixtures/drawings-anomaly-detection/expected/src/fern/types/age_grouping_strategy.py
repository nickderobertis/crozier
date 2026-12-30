

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class AgeGroupingStrategy(enum.StrEnum):
    """
    Enumeration for age grouping strategies.
    """

    YEARLY = "yearly"
    CUSTOM = "custom"

    def visit(self, yearly: typing.Callable[[], T_Result], custom: typing.Callable[[], T_Result]) -> T_Result:
        if self is AgeGroupingStrategy.YEARLY:
            return yearly()
        if self is AgeGroupingStrategy.CUSTOM:
            return custom()
