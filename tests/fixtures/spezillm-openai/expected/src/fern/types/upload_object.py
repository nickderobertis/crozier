

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class UploadObject(enum.StrEnum):
    """
    The object type, which is always "upload".
    """

    UPLOAD = "upload"

    def visit(self, upload: typing.Callable[[], T_Result]) -> T_Result:
        if self is UploadObject.UPLOAD:
            return upload()
