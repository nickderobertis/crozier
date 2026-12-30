

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .siprec_participant_view import SiprecParticipantView
from .siprec_session_view_data_mode import SiprecSessionViewDataMode
from .siprec_stream_view import SiprecStreamView


class SiprecSessionView(UniversalBaseModel):
    leg_id: str = pydantic.Field()
    """
    Leg carrying the recording session.
    """

    session_id: typing.Optional[str] = pydantic.Field(default=None)
    """
    Communication session being recorded, from the metadata's sessionrecordingassoc.
    """

    data_mode: typing.Optional[SiprecSessionViewDataMode] = pydantic.Field(default=None)
    """
    Data mode of the most recently applied metadata document (RFC 7865 §6.1).
    """

    room_id: typing.Optional[str] = pydantic.Field(default=None)
    """
    Room this session's streams were attached to, when SIPREC_ROOM_MODE placed them in one.
    """

    participants: typing.List[SiprecParticipantView] = pydantic.Field()
    """
    Every party currently recorded by this session.
    """

    streams: typing.List[SiprecStreamView] = pydantic.Field()
    """
    Every negotiated media stream, joined to the participant it carries.
    """

    metadata: typing.Optional[str] = pydantic.Field(default=None)
    """
    The raw rs-metadata XML document as most recently received.
    """

    warnings: typing.Optional[typing.List[str]] = pydantic.Field(default=None)
    """
    What could be disproved about the metadata by the SDP it arrived with. Non-empty means the participant attributed to a stream may be wrong; the session is still recorded. Empty means nothing was disproved, which is not an assertion that the mapping is correct — an offer with no labels or no a=ssrc cname gives nothing to check against.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
