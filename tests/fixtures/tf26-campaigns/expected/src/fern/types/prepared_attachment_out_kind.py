

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class PreparedAttachmentOutKind(enum.StrEnum):
    IMAGE = "image"
    TEXT = "text"
    DOCUMENT = "document"

    def visit(
        self,
        image: typing.Callable[[], T_Result],
        text: typing.Callable[[], T_Result],
        document: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is PreparedAttachmentOutKind.IMAGE:
            return image()
        if self is PreparedAttachmentOutKind.TEXT:
            return text()
        if self is PreparedAttachmentOutKind.DOCUMENT:
            return document()
