

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class MessageContentImageFileObjectImageFileDetail(enum.StrEnum):
    """
    Specifies the detail level of the image if specified by the user. `low` uses fewer tokens, you can opt in to high resolution using `high`.
    """

    AUTO = "auto"
    LOW = "low"
    HIGH = "high"

    def visit(
        self,
        auto: typing.Callable[[], T_Result],
        low: typing.Callable[[], T_Result],
        high: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is MessageContentImageFileObjectImageFileDetail.AUTO:
            return auto()
        if self is MessageContentImageFileObjectImageFileDetail.LOW:
            return low()
        if self is MessageContentImageFileObjectImageFileDetail.HIGH:
            return high()
