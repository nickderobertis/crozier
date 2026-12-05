

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class RealtimeServerEventConversationItemInputAudioTranscriptionCompletedType(enum.StrEnum):
    """
    The event type, must be
    `conversation.item.input_audio_transcription.completed`.
    """

    CONVERSATION_ITEM_INPUT_AUDIO_TRANSCRIPTION_COMPLETED = "conversation.item.input_audio_transcription.completed"

    def visit(self, conversation_item_input_audio_transcription_completed: typing.Callable[[], T_Result]) -> T_Result:
        if (
            self
            is RealtimeServerEventConversationItemInputAudioTranscriptionCompletedType.CONVERSATION_ITEM_INPUT_AUDIO_TRANSCRIPTION_COMPLETED
        ):
            return conversation_item_input_audio_transcription_completed()
