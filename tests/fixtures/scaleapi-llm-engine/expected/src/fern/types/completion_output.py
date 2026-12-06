

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .token_output import TokenOutput


class CompletionOutput(UniversalBaseModel):
    """
    Represents the output of a completion request to a model.
    """

    text: str
    num_prompt_tokens: typing.Optional[int] = None
    num_completion_tokens: int
    tokens: typing.Optional[typing.List[TokenOutput]] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
