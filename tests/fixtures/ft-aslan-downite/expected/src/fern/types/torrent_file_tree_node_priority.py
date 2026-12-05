

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class TorrentFileTreeNodePriority(enum.StrEnum):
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
        if self is TorrentFileTreeNodePriority.NONE:
            return none()
        if self is TorrentFileTreeNodePriority.LOW:
            return low()
        if self is TorrentFileTreeNodePriority.NORMAL:
            return normal()
        if self is TorrentFileTreeNodePriority.HIGH:
            return high()
        if self is TorrentFileTreeNodePriority.MAXIMUM:
            return maximum()
