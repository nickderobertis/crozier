

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class AssetChangeStatus(enum.StrEnum):
    """
    Indicates whether the asset is newly discovered, has changed since last evaluated, or is unchanged.
    """

    NEW = "new"
    CHANGED = "changed"
    UNCHANGED = "unchanged"

    def visit(
        self,
        new: typing.Callable[[], T_Result],
        changed: typing.Callable[[], T_Result],
        unchanged: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is AssetChangeStatus.NEW:
            return new()
        if self is AssetChangeStatus.CHANGED:
            return changed()
        if self is AssetChangeStatus.UNCHANGED:
            return unchanged()
