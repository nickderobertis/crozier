

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .realtime_server_event_response_function_call_arguments_delta_type import (
    RealtimeServerEventResponseFunctionCallArgumentsDeltaType,
)


class RealtimeServerEventResponseFunctionCallArgumentsDelta(UniversalBaseModel):
    """
    Returned when the model-generated function call arguments are updated.
    """

    event_id: str = pydantic.Field()
    """
    The unique ID of the server event.
    """

    type: RealtimeServerEventResponseFunctionCallArgumentsDeltaType = pydantic.Field()
    """
    The event type, must be `response.function_call_arguments.delta`.
    """

    response_id: str = pydantic.Field()
    """
    The ID of the response.
    """

    item_id: str = pydantic.Field()
    """
    The ID of the function call item.
    """

    output_index: int = pydantic.Field()
    """
    The index of the output item in the response.
    """

    call_id: str = pydantic.Field()
    """
    The ID of the function call.
    """

    delta: str = pydantic.Field()
    """
    The arguments delta as a JSON string.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
