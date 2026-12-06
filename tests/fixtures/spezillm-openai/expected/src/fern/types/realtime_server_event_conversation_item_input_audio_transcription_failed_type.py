

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class RealtimeServerEventConversationItemInputAudioTranscriptionFailedType(enum.StrEnum):
    """
    The event type, must be
    `conversation.item.input_audio_transcription.failed`.
    """

    CONVERSATION_ITEM_INPUT_AUDIO_TRANSCRIPTION_FAILED = "conversation.item.input_audio_transcription.failed"

    def visit(self, conversation_item_input_audio_transcription_failed: typing.Callable[[], T_Result]) -> T_Result:
        if (
            self
            is RealtimeServerEventConversationItemInputAudioTranscriptionFailedType.CONVERSATION_ITEM_INPUT_AUDIO_TRANSCRIPTION_FAILED
        ):
            return conversation_item_input_audio_transcription_failed()
