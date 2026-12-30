

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .money import Money


class ProductSentimentPolarityResult(UniversalBaseModel):
    score: float = pydantic.Field()
    """
    0 - very negative, 1 - subtly negative, 2 - subtly positive, 3 - very positive
    """

    passed: typing.Optional[bool] = pydantic.Field(default=None)
    """
    Fails if subtly or very negative
    """

    details: typing.Optional[str] = pydantic.Field(default=None)
    """
    Short human-readable description of the result
    """

    cost: typing.Optional[Money] = None
    raw_response: typing.Optional[str] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
