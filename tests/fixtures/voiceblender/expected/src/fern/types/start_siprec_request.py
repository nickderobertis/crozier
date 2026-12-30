

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class StartSiprecRequest(UniversalBaseModel):
    srs_uri: str = pydantic.Field()
    """
    SIP URI of the session recording server, e.g. "sip:srs@recorder.example.com:5060;transport=tcp". A recording session carries the metadata document alongside the SDP and exceeds the UDP message limit, so the target should accept TCP. The transport comes from the URI: ";transport=tcp", or "sips:" / ";transport=tls" for TLS.
    """

    leg_ids: typing.Optional[typing.List[str]] = pydantic.Field(default=None)
    """
    Which participants to record. Each entry is either a leg ID (that leg's own audio) or "<legID>#<streamID>" for one of a leg's secondary audio streams mixed into the room. Empty or absent records every participant. An entry that is not in the room is a 404.
    """

    session_id: typing.Optional[str] = pydantic.Field(default=None)
    """
    Communication session identifier put in the recording metadata. Defaults to the room ID.
    """

    app_id: typing.Optional[str] = pydantic.Field(default=None)
    """
    Application identifier tagged onto the resulting leg and its events.
    """

    auth_username: typing.Optional[str] = pydantic.Field(default=None)
    """
    SIP digest username, when the recording server challenges the INVITE.
    """

    auth_password: typing.Optional[str] = pydantic.Field(default=None)
    """
    SIP digest password, when the recording server challenges the INVITE.
    """

    headers: typing.Optional[typing.Dict[str, str]] = pydantic.Field(default=None)
    """
    Extra SIP headers to include in the INVITE. Require: siprec is always sent.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
