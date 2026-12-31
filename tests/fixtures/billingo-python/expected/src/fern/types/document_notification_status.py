

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class DocumentNotificationStatus(enum.StrEnum):
    CLOSED = "closed"
    DOWNLOADED = "downloaded"
    FAILED = "failed"
    NONE = "none"
    OPENED = "opened"
    READED = "readed"

    def visit(
        self,
        closed: typing.Callable[[], T_Result],
        downloaded: typing.Callable[[], T_Result],
        failed: typing.Callable[[], T_Result],
        none: typing.Callable[[], T_Result],
        opened: typing.Callable[[], T_Result],
        readed: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is DocumentNotificationStatus.CLOSED:
            return closed()
        if self is DocumentNotificationStatus.DOWNLOADED:
            return downloaded()
        if self is DocumentNotificationStatus.FAILED:
            return failed()
        if self is DocumentNotificationStatus.NONE:
            return none()
        if self is DocumentNotificationStatus.OPENED:
            return opened()
        if self is DocumentNotificationStatus.READED:
            return readed()
