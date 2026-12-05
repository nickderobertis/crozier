

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .realtime_response_status_details_error import RealtimeResponseStatusDetailsError
from .realtime_response_status_details_reason import RealtimeResponseStatusDetailsReason
from .realtime_response_status_details_type import RealtimeResponseStatusDetailsType


class RealtimeResponseStatusDetails(UniversalBaseModel):
    """
    Additional details about the status.
    """

    type: typing.Optional[RealtimeResponseStatusDetailsType] = pydantic.Field(default=None)
    """
    The type of error that caused the response to fail, corresponding 
    with the `status` field (`completed`, `cancelled`, `incomplete`, 
    `failed`).
    """

    reason: typing.Optional[RealtimeResponseStatusDetailsReason] = pydantic.Field(default=None)
    """
    The reason the Response did not complete. For a `cancelled` Response, 
    one of `turn_detected` (the server VAD detected a new start of speech) 
    or `client_cancelled` (the client sent a cancel event). For an 
    `incomplete` Response, one of `max_output_tokens` or `content_filter` 
    (the server-side safety filter activated and cut off the response).
    """

    error: typing.Optional[RealtimeResponseStatusDetailsError] = pydantic.Field(default=None)
    """
    A description of the error that caused the response to fail, 
    populated when the `status` is `failed`.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
