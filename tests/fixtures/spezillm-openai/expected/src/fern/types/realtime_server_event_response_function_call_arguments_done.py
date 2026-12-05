

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .realtime_server_event_response_function_call_arguments_done_type import (
    RealtimeServerEventResponseFunctionCallArgumentsDoneType,
)


class RealtimeServerEventResponseFunctionCallArgumentsDone(UniversalBaseModel):
    """
    Returned when the model-generated function call arguments are done streaming.
    Also emitted when a Response is interrupted, incomplete, or cancelled.
    """

    event_id: str = pydantic.Field()
    """
    The unique ID of the server event.
    """

    type: RealtimeServerEventResponseFunctionCallArgumentsDoneType = pydantic.Field()
    """
    The event type, must be `response.function_call_arguments.done`.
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

    arguments: str = pydantic.Field()
    """
    The final arguments as a JSON string.
    """

    name: str = pydantic.Field()
    """
    The name of the function to call.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
