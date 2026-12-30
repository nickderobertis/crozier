

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class MailV1ItemAttachmentType(enum.StrEnum):
    """
    "item" (default) or "block".
    """

    EMPTY = ""
    ITEM = "item"
    BLOCK = "block"

    def visit(
        self,
        empty: typing.Callable[[], T_Result],
        item: typing.Callable[[], T_Result],
        block: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is MailV1ItemAttachmentType.EMPTY:
            return empty()
        if self is MailV1ItemAttachmentType.ITEM:
            return item()
        if self is MailV1ItemAttachmentType.BLOCK:
            return block()
