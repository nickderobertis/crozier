

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .choice1 import Choice1
from .completion_usage import CompletionUsage
from .create_chat_completion_stream_response_object import CreateChatCompletionStreamResponseObject
from .service_tier import ServiceTier


class CreateChatCompletionStreamResponse(UniversalBaseModel):
    id: str = pydantic.Field()
    """
    A unique identifier for the chat completion. Each chunk has the same ID.
    """

    choices: typing.List[Choice1] = pydantic.Field()
    """
    A list of chat completion choices. Can contain more than one elements if `n` is greater than 1. Can also be empty for the
    last chunk if you set `stream_options: {"include_usage": true}`.
    """

    created: int = pydantic.Field()
    """
    The Unix timestamp (in seconds) of when the chat completion was created. Each chunk has the same timestamp.
    """

    model: str = pydantic.Field()
    """
    The model to generate the completion.
    """

    service_tier: typing.Optional[ServiceTier] = None
    system_fingerprint: typing.Optional[str] = pydantic.Field(default=None)
    """
    This fingerprint represents the backend configuration that the model runs with.
    Can be used in conjunction with the `seed` request parameter to understand when backend changes have been made that might impact determinism.
    """

    object: CreateChatCompletionStreamResponseObject = pydantic.Field()
    """
    The object type, which is always `chat.completion.chunk`.
    """

    usage: typing.Optional[CompletionUsage] = pydantic.Field(default=None)
    """
    An optional field that will only be present when you set
    `stream_options: {"include_usage": true}` in your request. When present, it
    contains a null value **except for the last chunk** which contains the
    token usage statistics for the entire request.
    
    **NOTE:** If the stream is interrupted or cancelled, you may not
    receive the final usage chunk which contains the total token usage for
    the request.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
