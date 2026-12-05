

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .realtime_server_event_input_audio_buffer_committed_type import RealtimeServerEventInputAudioBufferCommittedType


class RealtimeServerEventInputAudioBufferCommitted(UniversalBaseModel):
    """
    Returned when an input audio buffer is committed, either by the client or
    automatically in server VAD mode. The `item_id` property is the ID of the user
    message item that will be created, thus a `conversation.item.created` event
    will also be sent to the client.
    """

    event_id: str = pydantic.Field()
    """
    The unique ID of the server event.
    """

    type: RealtimeServerEventInputAudioBufferCommittedType = pydantic.Field()
    """
    The event type, must be `input_audio_buffer.committed`.
    """

    previous_item_id: str = pydantic.Field()
    """
    The ID of the preceding item after which the new item will be inserted.
    """

    item_id: str = pydantic.Field()
    """
    The ID of the user message item that will be created.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
