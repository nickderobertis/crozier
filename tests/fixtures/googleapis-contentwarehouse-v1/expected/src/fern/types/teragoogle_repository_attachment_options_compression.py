

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class TeragoogleRepositoryAttachmentOptionsCompression(enum.StrEnum):
    COMPRESSION_NONE = "COMPRESSION_NONE"
    COMPRESSION_ZIPPY = "COMPRESSION_ZIPPY"

    def visit(
        self, compression_none: typing.Callable[[], T_Result], compression_zippy: typing.Callable[[], T_Result]
    ) -> T_Result:
        if self is TeragoogleRepositoryAttachmentOptionsCompression.COMPRESSION_NONE:
            return compression_none()
        if self is TeragoogleRepositoryAttachmentOptionsCompression.COMPRESSION_ZIPPY:
            return compression_zippy()
