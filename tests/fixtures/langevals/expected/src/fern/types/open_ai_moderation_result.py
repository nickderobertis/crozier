

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .money import Money


class OpenAiModerationResult(UniversalBaseModel):
    score: float = pydantic.Field()
    """
    The model's confidence on primary category where the input violates the OpenAI's policy. The value is between 0 and 1, where higher values denote higher confidence.
    """

    passed: typing.Optional[bool] = None
    details: typing.Optional[str] = pydantic.Field(default=None)
    """
    Short human-readable description of the result
    """

    cost: typing.Optional[Money] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
