

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class TorrentFileFlatTreeNodePriority(enum.StrEnum):
    NONE = "none"
    LOW = "low"
    NORMAL = "normal"
    HIGH = "high"
    MAXIMUM = "maximum"

    def visit(
        self,
        none: typing.Callable[[], T_Result],
        low: typing.Callable[[], T_Result],
        normal: typing.Callable[[], T_Result],
        high: typing.Callable[[], T_Result],
        maximum: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is TorrentFileFlatTreeNodePriority.NONE:
            return none()
        if self is TorrentFileFlatTreeNodePriority.LOW:
            return low()
        if self is TorrentFileFlatTreeNodePriority.NORMAL:
            return normal()
        if self is TorrentFileFlatTreeNodePriority.HIGH:
            return high()
        if self is TorrentFileFlatTreeNodePriority.MAXIMUM:
            return maximum()
