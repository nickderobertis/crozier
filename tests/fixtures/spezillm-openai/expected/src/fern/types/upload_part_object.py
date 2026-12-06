

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class UploadPartObject(enum.StrEnum):
    """
    The object type, which is always `upload.part`.
    """

    UPLOAD_PART = "upload.part"

    def visit(self, upload_part: typing.Callable[[], T_Result]) -> T_Result:
        if self is UploadPartObject.UPLOAD_PART:
            return upload_part()
