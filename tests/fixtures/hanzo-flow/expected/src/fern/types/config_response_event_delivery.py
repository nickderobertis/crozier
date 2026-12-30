

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class ConfigResponseEventDelivery(enum.StrEnum):
    POLLING = "polling"
    STREAMING = "streaming"
    DIRECT = "direct"

    def visit(
        self,
        polling: typing.Callable[[], T_Result],
        streaming: typing.Callable[[], T_Result],
        direct: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is ConfigResponseEventDelivery.POLLING:
            return polling()
        if self is ConfigResponseEventDelivery.STREAMING:
            return streaming()
        if self is ConfigResponseEventDelivery.DIRECT:
            return direct()
