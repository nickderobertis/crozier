

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class MessageContentImageUrlObjectImageUrlDetail(enum.StrEnum):
    """
    Specifies the detail level of the image. `low` uses fewer tokens, you can opt in to high resolution using `high`. Default value is `auto`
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
        if self is MessageContentImageUrlObjectImageUrlDetail.AUTO:
            return auto()
        if self is MessageContentImageUrlObjectImageUrlDetail.LOW:
            return low()
        if self is MessageContentImageUrlObjectImageUrlDetail.HIGH:
            return high()
