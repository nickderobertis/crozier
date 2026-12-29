

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class AssetRejectReason(enum.StrEnum):
    """
    Rejection reason if rejected
    """

    DUPLICATE = "duplicate"
    UNSUPPORTED_FORMAT = "unsupported-format"

    def visit(
        self, duplicate: typing.Callable[[], T_Result], unsupported_format: typing.Callable[[], T_Result]
    ) -> T_Result:
        if self is AssetRejectReason.DUPLICATE:
            return duplicate()
        if self is AssetRejectReason.UNSUPPORTED_FORMAT:
            return unsupported_format()
