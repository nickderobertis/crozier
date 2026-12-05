

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .realtime_server_event_response_content_part_added_part import RealtimeServerEventResponseContentPartAddedPart
from .realtime_server_event_response_content_part_added_type import RealtimeServerEventResponseContentPartAddedType


class RealtimeServerEventResponseContentPartAdded(UniversalBaseModel):
    """
    Returned when a new content part is added to an assistant message item during
    response generation.
    """

    event_id: str = pydantic.Field()
    """
    The unique ID of the server event.
    """

    type: RealtimeServerEventResponseContentPartAddedType = pydantic.Field()
    """
    The event type, must be `response.content_part.added`.
    """

    response_id: str = pydantic.Field()
    """
    The ID of the response.
    """

    item_id: str = pydantic.Field()
    """
    The ID of the item to which the content part was added.
    """

    output_index: int = pydantic.Field()
    """
    The index of the output item in the response.
    """

    content_index: int = pydantic.Field()
    """
    The index of the content part in the item's content array.
    """

    part: RealtimeServerEventResponseContentPartAddedPart = pydantic.Field()
    """
    The content part that was added.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
