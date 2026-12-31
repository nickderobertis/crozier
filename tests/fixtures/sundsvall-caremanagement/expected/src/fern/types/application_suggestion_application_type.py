

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class ApplicationSuggestionApplicationType(enum.StrEnum):
    """
    The application type the slug maps to
    """

    NEW = "NEW"
    RENEWAL = "RENEWAL"
    SUPPLEMENTARY = "SUPPLEMENTARY"

    def visit(
        self,
        new: typing.Callable[[], T_Result],
        renewal: typing.Callable[[], T_Result],
        supplementary: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is ApplicationSuggestionApplicationType.NEW:
            return new()
        if self is ApplicationSuggestionApplicationType.RENEWAL:
            return renewal()
        if self is ApplicationSuggestionApplicationType.SUPPLEMENTARY:
            return supplementary()
