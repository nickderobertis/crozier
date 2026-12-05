

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .realtime_server_event_session_updated_type import RealtimeServerEventSessionUpdatedType
from .realtime_session import RealtimeSession


class RealtimeServerEventSessionUpdated(UniversalBaseModel):
    """
    Returned when a session is updated with a `session.update` event, unless
    there is an error.
    """

    event_id: str = pydantic.Field()
    """
    The unique ID of the server event.
    """

    type: RealtimeServerEventSessionUpdatedType = pydantic.Field()
    """
    The event type, must be `session.updated`.
    """

    session: RealtimeSession

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
