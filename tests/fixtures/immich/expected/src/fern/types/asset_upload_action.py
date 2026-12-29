

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class AssetUploadAction(enum.StrEnum):
    """
    Upload action
    """

    ACCEPT = "accept"
    REJECT = "reject"

    def visit(self, accept: typing.Callable[[], T_Result], reject: typing.Callable[[], T_Result]) -> T_Result:
        if self is AssetUploadAction.ACCEPT:
            return accept()
        if self is AssetUploadAction.REJECT:
            return reject()
