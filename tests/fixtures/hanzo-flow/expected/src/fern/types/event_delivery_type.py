

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class EventDeliveryType(enum.StrEnum):
    STREAMING = "streaming"
    DIRECT = "direct"
    POLLING = "polling"

    def visit(
        self,
        streaming: typing.Callable[[], T_Result],
        direct: typing.Callable[[], T_Result],
        polling: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is EventDeliveryType.STREAMING:
            return streaming()
        if self is EventDeliveryType.DIRECT:
            return direct()
        if self is EventDeliveryType.POLLING:
            return polling()
