

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .realtime_response import RealtimeResponse
from .realtime_server_event_response_created_type import RealtimeServerEventResponseCreatedType


class RealtimeServerEventResponseCreated(UniversalBaseModel):
    """
    Returned when a new Response is created. The first event of response creation,
    where the response is in an initial state of `in_progress`.
    """

    event_id: str = pydantic.Field()
    """
    The unique ID of the server event.
    """

    type: RealtimeServerEventResponseCreatedType = pydantic.Field()
    """
    The event type, must be `response.created`.
    """

    response: RealtimeResponse

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
