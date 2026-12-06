

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .completion_tokens_details import CompletionTokensDetails
from .prompt_tokens_details import PromptTokensDetails


class CompletionUsage(UniversalBaseModel):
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

    completion_tokens_details: typing.Optional[CompletionTokensDetails] = pydantic.Field(default=None)
    """
    Breakdown of tokens used in a completion.
    """

    prompt_tokens_details: typing.Optional[PromptTokensDetails] = pydantic.Field(default=None)
    """
    Breakdown of tokens used in the prompt.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
