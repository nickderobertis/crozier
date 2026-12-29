

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .siprec_stream_view_direction import SiprecStreamViewDirection


class SiprecStreamView(UniversalBaseModel):
    leg_stream_id: str = pydantic.Field()
    """
    Identifier of the leg stream carrying this recorded media, as used by /v1/legs/{id}/streams.
    """

    mid: typing.Optional[str] = pydantic.Field(default=None)
    """
    The stream's SDP a=mid token (RFC 5888).
    """

    label: typing.Optional[str] = pydantic.Field(default=None)
    """
    The stream's a=label value (RFC 4574). This is the key that binds the m= section to the recording metadata.
    """

    direction: typing.Optional[SiprecStreamViewDirection] = pydantic.Field(default=None)
    """
    Negotiated media direction. Always recvonly or inactive: a recording server never transmits.
    """

    codec: typing.Optional[str] = pydantic.Field(default=None)
    """
    Codec negotiated for this stream.
    """

    room_id: typing.Optional[str] = pydantic.Field(default=None)
    """
    Room this stream's audio is mixed into, when it has been attached to one.
    """

    role: typing.Optional[str] = pydantic.Field(default=None)
    """
    Routing role of this stream within its room. Defaults to the participant's identity.
    """

    participant_id: typing.Optional[str] = pydantic.Field(default=None)
    """
    Participant whose audio arrives on this stream, from the metadata's participantstreamassoc send binding.
    """

    participant_aor: typing.Optional[str] = pydantic.Field(default=None)
    """
    Address of record of the participant sending on this stream.
    """

    participant_name: typing.Optional[str] = pydantic.Field(default=None)
    """
    Display name of the participant sending on this stream.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
