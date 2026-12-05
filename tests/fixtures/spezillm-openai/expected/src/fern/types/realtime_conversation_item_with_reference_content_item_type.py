

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class RealtimeConversationItemWithReferenceContentItemType(enum.StrEnum):
    """
    The content type (`input_text`, `input_audio`, `item_reference`, `text`).
    """

    INPUT_AUDIO = "input_audio"
    INPUT_TEXT = "input_text"
    ITEM_REFERENCE = "item_reference"
    TEXT = "text"

    def visit(
        self,
        input_audio: typing.Callable[[], T_Result],
        input_text: typing.Callable[[], T_Result],
        item_reference: typing.Callable[[], T_Result],
        text: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is RealtimeConversationItemWithReferenceContentItemType.INPUT_AUDIO:
            return input_audio()
        if self is RealtimeConversationItemWithReferenceContentItemType.INPUT_TEXT:
            return input_text()
        if self is RealtimeConversationItemWithReferenceContentItemType.ITEM_REFERENCE:
            return item_reference()
        if self is RealtimeConversationItemWithReferenceContentItemType.TEXT:
            return text()
