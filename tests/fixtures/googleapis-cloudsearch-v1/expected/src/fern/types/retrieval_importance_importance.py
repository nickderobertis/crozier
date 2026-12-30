

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class RetrievalImportanceImportance(enum.StrEnum):
    """
    Indicates the ranking importance given to property when it is matched during retrieval. Once set, the token importance of a property cannot be changed.
    """

    DEFAULT = "DEFAULT"
    HIGHEST = "HIGHEST"
    HIGH = "HIGH"
    LOW = "LOW"
    NONE = "NONE"

    def visit(
        self,
        default: typing.Callable[[], T_Result],
        highest: typing.Callable[[], T_Result],
        high: typing.Callable[[], T_Result],
        low: typing.Callable[[], T_Result],
        none: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is RetrievalImportanceImportance.DEFAULT:
            return default()
        if self is RetrievalImportanceImportance.HIGHEST:
            return highest()
        if self is RetrievalImportanceImportance.HIGH:
            return high()
        if self is RetrievalImportanceImportance.LOW:
            return low()
        if self is RetrievalImportanceImportance.NONE:
            return none()
