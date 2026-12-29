

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .money import Money


class CompetitorLlmFunctionCallResult(UniversalBaseModel):
    score: float = pydantic.Field()
    """
    Number of unique competitors mentioned
    """

    passed: typing.Optional[bool] = pydantic.Field(default=None)
    """
    Is the message related to the competitors
    """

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
