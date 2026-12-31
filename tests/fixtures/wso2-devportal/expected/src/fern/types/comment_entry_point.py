

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class CommentEntryPoint(enum.StrEnum):
    DEV_PORTAL = "devPortal"
    PUBLISHER = "publisher"

    def visit(self, dev_portal: typing.Callable[[], T_Result], publisher: typing.Callable[[], T_Result]) -> T_Result:
        if self is CommentEntryPoint.DEV_PORTAL:
            return dev_portal()
        if self is CommentEntryPoint.PUBLISHER:
            return publisher()
