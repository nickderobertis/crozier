

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class CompletionUsagePromptTokensDetails(UniversalBaseModel):
    """
    Breakdown of tokens used in the prompt.
    """

    audio_tokens: typing.Optional[int] = pydantic.Field(default=None)
    """
    Audio input tokens present in the prompt.
    """

    cached_tokens: typing.Optional[int] = pydantic.Field(default=None)
    """
    Cached tokens present in the prompt.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
