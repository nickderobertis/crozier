

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .realtime_client_event_response_cancel_type import RealtimeClientEventResponseCancelType


class RealtimeClientEventResponseCancel(UniversalBaseModel):
    """
    Send this event to cancel an in-progress response. The server will respond
    with a `response.cancelled` event or an error if there is no response to
    cancel.
    """

    event_id: typing.Optional[str] = pydantic.Field(default=None)
    """
    Optional client-generated ID used to identify this event.
    """

    type: RealtimeClientEventResponseCancelType = pydantic.Field()
    """
    The event type, must be `response.cancel`.
    """

    response_id: typing.Optional[str] = pydantic.Field(default=None)
    """
    A specific response ID to cancel - if not provided, will cancel an 
    in-progress response in the default conversation.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
