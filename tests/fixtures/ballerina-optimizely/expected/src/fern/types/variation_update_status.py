

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class VariationUpdateStatus(enum.StrEnum):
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
        if self is VariationUpdateStatus.ACTIVE:
            return active()
        if self is VariationUpdateStatus.PAUSED:
            return paused()
        if self is VariationUpdateStatus.ARCHIVED:
            return archived()
