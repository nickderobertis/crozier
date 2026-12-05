

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class FineTuneCompletionRequestInput(UniversalBaseModel):
    """
    The per-line training example of a fine-tuning input file for completions models
    """

    prompt: typing.Optional[str] = pydantic.Field(default=None)
    """
    The input prompt for this training example.
    """

    completion: typing.Optional[str] = pydantic.Field(default=None)
    """
    The desired completion for this training example.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
