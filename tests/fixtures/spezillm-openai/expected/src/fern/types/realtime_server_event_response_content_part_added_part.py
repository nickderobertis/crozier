

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .realtime_server_event_response_content_part_added_part_type import (
    RealtimeServerEventResponseContentPartAddedPartType,
)


class RealtimeServerEventResponseContentPartAddedPart(UniversalBaseModel):
    """
    The content part that was added.
    """

    type: typing.Optional[RealtimeServerEventResponseContentPartAddedPartType] = pydantic.Field(default=None)
    """
    The content type ("text", "audio").
    """

    text: typing.Optional[str] = pydantic.Field(default=None)
    """
    The text content (if type is "text").
    """

    audio: typing.Optional[str] = pydantic.Field(default=None)
    """
    Base64-encoded audio data (if type is "audio").
    """

    transcript: typing.Optional[str] = pydantic.Field(default=None)
    """
    The transcript of the audio (if type is "audio").
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
