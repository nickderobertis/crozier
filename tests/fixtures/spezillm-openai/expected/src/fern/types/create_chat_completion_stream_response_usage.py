

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class CreateChatCompletionStreamResponseUsage(UniversalBaseModel):
    """
    An optional field that will only be present when you set `stream_options: {"include_usage": true}` in your request.
    When present, it contains a null value except for the last chunk which contains the token usage statistics for the entire request.
    """

    completion_tokens: int = pydantic.Field()
    """
    Number of tokens in the generated completion.
    """

    prompt_tokens: int = pydantic.Field()
    """
    Number of tokens in the prompt.
    """

    total_tokens: int = pydantic.Field()
    """
    Total number of tokens used in the request (prompt + completion).
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
