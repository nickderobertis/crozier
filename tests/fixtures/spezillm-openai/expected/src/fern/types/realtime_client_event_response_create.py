

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .realtime_client_event_response_create_type import RealtimeClientEventResponseCreateType
from .realtime_response_create_params import RealtimeResponseCreateParams


class RealtimeClientEventResponseCreate(UniversalBaseModel):
    """
    This event instructs the server to create a Response, which means triggering
    model inference. When in Server VAD mode, the server will create Responses
    automatically.

    A Response will include at least one Item, and may have two, in which case
    the second will be a function call. These Items will be appended to the
    conversation history.

    The server will respond with a `response.created` event, events for Items
    and content created, and finally a `response.done` event to indicate the
    Response is complete.

    The `response.create` event includes inference configuration like
    `instructions`, and `temperature`. These fields will override the Session's
    configuration for this Response only.
    """

    event_id: typing.Optional[str] = pydantic.Field(default=None)
    """
    Optional client-generated ID used to identify this event.
    """

    type: RealtimeClientEventResponseCreateType = pydantic.Field()
    """
    The event type, must be `response.create`.
    """

    response: typing.Optional[RealtimeResponseCreateParams] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
