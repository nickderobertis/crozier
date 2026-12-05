

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class RealtimeServerEventResponseOutputItemDoneType(enum.StrEnum):
    """
    The event type, must be `response.output_item.done`.
    """

    RESPONSE_OUTPUT_ITEM_DONE = "response.output_item.done"

    def visit(self, response_output_item_done: typing.Callable[[], T_Result]) -> T_Result:
        if self is RealtimeServerEventResponseOutputItemDoneType.RESPONSE_OUTPUT_ITEM_DONE:
            return response_output_item_done()
