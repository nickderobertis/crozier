

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .realtime_response_usage_input_token_details import RealtimeResponseUsageInputTokenDetails
from .realtime_response_usage_output_token_details import RealtimeResponseUsageOutputTokenDetails


class RealtimeResponseUsage(UniversalBaseModel):
    """
    Usage statistics for the Response, this will correspond to billing. A
    Realtime API session will maintain a conversation context and append new
    Items to the Conversation, thus output from previous turns (text and
    audio tokens) will become the input for later turns.
    """

    total_tokens: typing.Optional[int] = pydantic.Field(default=None)
    """
    The total number of tokens in the Response including input and output 
    text and audio tokens.
    """

    input_tokens: typing.Optional[int] = pydantic.Field(default=None)
    """
    The number of input tokens used in the Response, including text and 
    audio tokens.
    """

    output_tokens: typing.Optional[int] = pydantic.Field(default=None)
    """
    The number of output tokens sent in the Response, including text and 
    audio tokens.
    """

    input_token_details: typing.Optional[RealtimeResponseUsageInputTokenDetails] = pydantic.Field(default=None)
    """
    Details about the input tokens used in the Response.
    """

    output_token_details: typing.Optional[RealtimeResponseUsageOutputTokenDetails] = pydantic.Field(default=None)
    """
    Details about the output tokens used in the Response.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
