

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class VariationStatus(enum.StrEnum):
    """
    Current status of the variation
    """

    ACTIVE = "active"
    PAUSED = "paused"
    ARCHIVED = "archived"

    def visit(
        self,
        active: typing.Callable[[], T_Result],
        paused: typing.Callable[[], T_Result],
        archived: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is VariationStatus.ACTIVE:
            return active()
        if self is VariationStatus.PAUSED:
            return paused()
        if self is VariationStatus.ARCHIVED:
            return archived()
