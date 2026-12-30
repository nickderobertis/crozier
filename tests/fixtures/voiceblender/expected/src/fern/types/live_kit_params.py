

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .live_kit_permissions import LiveKitPermissions


class LiveKitParams(UniversalBaseModel):
    url: typing.Optional[str] = pydantic.Field(default=None)
    """
    LiveKit server endpoint (wss://...). Overrides LIVEKIT_URL.
    """

    token: typing.Optional[str] = pydantic.Field(default=None)
    """
    Pre-signed LiveKit JWT. Mutually exclusive with `room`/`identity` (mint mode); if both are present the token wins.
    """

    room: typing.Optional[str] = pydantic.Field(default=None)
    """
    LiveKit room name. Required when minting (i.e. `token` is empty AND LIVEKIT_TOKEN_SIGNING_ENABLED=true).
    """

    identity: typing.Optional[str] = pydantic.Field(default=None)
    """
    LiveKit participant identity. Required when minting.
    """

    participant_name: typing.Optional[str] = pydantic.Field(default=None)
    """
    Display name for the participant; surfaces in LK Room UIs.
    """

    permissions: typing.Optional[LiveKitPermissions] = pydantic.Field(default=None)
    """
    LiveKit grant flags. Nil pointers default to publish=true, subscribe=true, data=false, admin=false.
    """

    token_ttl: typing.Optional[str] = pydantic.Field(default=None)
    """
    Go duration string (e.g. "30m", "6h"). Used only when minting. Defaults to LIVEKIT_DEFAULT_TOKEN_TTL (6h).
    """

    opus_bitrate: typing.Optional[int] = pydantic.Field(default=None)
    """
    Override LIVEKIT_OPUS_BITRATE for this leg. 6000..510000.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
