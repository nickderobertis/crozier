

import typing

from ...core import enum

T_Result = typing.TypeVar("T_Result")


class PostCollectionsIdDocumentsCreateTextRequestType(enum.StrEnum):
    TXT = "txt"
    MD = "md"

    def visit(self, txt: typing.Callable[[], T_Result], md: typing.Callable[[], T_Result]) -> T_Result:
        if self is PostCollectionsIdDocumentsCreateTextRequestType.TXT:
            return txt()
        if self is PostCollectionsIdDocumentsCreateTextRequestType.MD:
            return md()
