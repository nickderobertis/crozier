

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .leg_stream_view_desired_direction import LegStreamViewDesiredDirection
from .leg_stream_view_direction import LegStreamViewDirection
from .leg_stream_view_state import LegStreamViewState


class LegStreamView(UniversalBaseModel):
    id: str = pydantic.Field()
    """
    Stream identifier, stable for the life of the dialog. The primary stream is always "0".
    """

    mid: typing.Optional[str] = pydantic.Field(default=None)
    """
    The stream's SDP a=mid token (RFC 5888), used to correlate it across offer/answer.
    """

    index: int = pydantic.Field()
    """
    Position of the stream's m= line in the SDP. Fixed for the life of the dialog (RFC 3264 §8).
    """

    primary: bool = pydantic.Field()
    """
    True for the call's main bidirectional audio stream, which cannot be removed or attached to a room independently.
    """

    state: LegStreamViewState = pydantic.Field()
    """
    Negotiation state.
    """

    direction: LegStreamViewDirection = pydantic.Field()
    """
    Negotiated media direction from this server's point of view.
    """

    desired_direction: typing.Optional[LegStreamViewDesiredDirection] = pydantic.Field(default=None)
    """
    Direction requested by the application. Survives hold/unhold, unlike the negotiated direction.
    """

    codec: typing.Optional[str] = pydantic.Field(default=None)
    """
    Codec negotiated for this stream. Streams on one leg may use different codecs.
    """

    sample_rate: typing.Optional[int] = pydantic.Field(default=None)
    """
    Native sample rate of the stream's codec, in Hz.
    """

    local_port: typing.Optional[int] = pydantic.Field(default=None)
    """
    Local RTP port. Each stream binds its own port; a shared transport is undefined without BUNDLE (RFC 9143).
    """

    remote_addr: typing.Optional[str] = pydantic.Field(default=None)
    """
    Remote RTP address media is currently sent to.
    """

    label: typing.Optional[str] = pydantic.Field(default=None)
    """
    The stream's a=label value (RFC 4574), for correlating it with external metadata.
    """

    content: typing.Optional[str] = pydantic.Field(default=None)
    """
    The stream's a=content value (RFC 4796), e.g. "main" for original audio and "alt" for a translated feed.
    """

    lang: typing.Optional[str] = pydantic.Field(default=None)
    """
    The stream's a=lang value (RFC 8866): a BCP 47 language tag such as "en" or "es-ES".
    """

    room_id: typing.Optional[str] = pydantic.Field(default=None)
    """
    Room this stream's audio is mixed into. A secondary stream may sit in a different room than its leg.
    """

    role: typing.Optional[str] = pydantic.Field(default=None)
    """
    Routing role of this stream within its room. Streams carry their own role, independent of their leg's.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
