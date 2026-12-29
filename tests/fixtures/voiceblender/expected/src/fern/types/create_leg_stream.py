

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .create_leg_stream_content import CreateLegStreamContent
from .create_leg_stream_direction import CreateLegStreamDirection


class CreateLegStream(UniversalBaseModel):
    direction: typing.Optional[CreateLegStreamDirection] = pydantic.Field(default=None)
    """
    Media direction for this stream, from this server's point of view. Defaults to sendrecv.
    """

    lang: typing.Optional[str] = pydantic.Field(default=None)
    """
    BCP 47 language tag advertised as a=lang (RFC 8866), e.g. "es-ES" for a Spanish translation feed.
    """

    content: typing.Optional[CreateLegStreamContent] = pydantic.Field(default=None)
    """
    Value advertised as a=content (RFC 4796). Use "alt" for an alternative feed such as a translation.
    """

    label: typing.Optional[str] = pydantic.Field(default=None)
    """
    Value advertised as a=label (RFC 4574), for correlating the stream with external metadata.
    """

    room_id: typing.Optional[str] = pydantic.Field(default=None)
    """
    Room to mix this stream into once the call connects. May differ from the leg's own room_id, which governs the primary stream.
    """

    role: typing.Optional[str] = pydantic.Field(default=None)
    """
    Routing role for this stream inside its room.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
