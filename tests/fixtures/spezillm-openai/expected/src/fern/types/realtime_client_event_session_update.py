

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .realtime_client_event_session_update_type import RealtimeClientEventSessionUpdateType
from .realtime_session_create_request import RealtimeSessionCreateRequest


class RealtimeClientEventSessionUpdate(UniversalBaseModel):
    """
    Send this event to update the session’s default configuration. The client may
    send this event at any time to update the session configuration, and any
    field may be updated at any time, except for "voice". The server will respond
    with a `session.updated` event that shows the full effective configuration.
    Only fields that are present are updated, thus the correct way to clear a
    field like "instructions" is to pass an empty string.
    """

    event_id: typing.Optional[str] = pydantic.Field(default=None)
    """
    Optional client-generated ID used to identify this event.
    """

    type: RealtimeClientEventSessionUpdateType = pydantic.Field()
    """
    The event type, must be `session.update`.
    """

    session: RealtimeSessionCreateRequest

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
