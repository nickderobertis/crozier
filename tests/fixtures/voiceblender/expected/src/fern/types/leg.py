

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .leg_state import LegState
from .leg_type import LegType


class Leg(UniversalBaseModel):
    instance_id: typing.Optional[str] = pydantic.Field(default=None)
    """
    Instance identifier
    """

    id: str = pydantic.Field()
    """
    Unique leg identifier (UUID)
    """

    type: LegType = pydantic.Field()
    """
    Leg type
    """

    state: LegState = pydantic.Field()
    """
    Leg state
    """

    room_id: typing.Optional[str] = pydantic.Field(default=None)
    """
    Room ID if the leg is in a room, empty otherwise
    """

    muted: bool = pydantic.Field()
    """
    Whether the leg is muted (cannot be heard by others)
    """

    deaf: bool = pydantic.Field()
    """
    Whether the leg is deaf (cannot hear others)
    """

    accept_dtmf: bool = pydantic.Field()
    """
    Whether the leg receives DTMF digits broadcast from other legs in the same room. Defaults to true.
    """

    held: bool = pydantic.Field()
    """
    Whether the call is on hold (SIP legs only)
    """

    role: typing.Optional[str] = pydantic.Field(default=None)
    """
    Routing role used by the room's audio routing matrix (e.g. "customer", "agent", "supervisor"). Empty string means unroled (full mesh).
    """

    app_id: typing.Optional[str] = pydantic.Field(default=None)
    """
    Application identifier for event stream filtering.
    """

    sip_headers: typing.Optional[typing.Dict[str, str]] = pydantic.Field(default=None)
    """
    Deprecated: X-* headers from the inbound INVITE. Only present on sip_inbound legs. Use `headers` for new code; it carries the same map plus surfaces handshake headers for websocket legs.
    """

    headers: typing.Optional[typing.Dict[str, str]] = pydantic.Field(default=None)
    """
    Custom protocol headers exposed by the leg's transport — X-/P- headers from a SIP INVITE, the WebSocket upgrade request, or supplied at outbound dial time.
    """

    custom_data: typing.Optional[typing.Any] = pydantic.Field(default=None)
    """
    Opaque application JSON attached to the leg. Any JSON value is accepted (object, array, string, number, boolean). It is echoed on the leg view and carried at the top level of every event published for this leg, so external state can be correlated without keeping a leg_id lookup table. Capped by CUSTOM_DATA_MAX_BYTES (default 1024 bytes, 0 = unlimited).
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
