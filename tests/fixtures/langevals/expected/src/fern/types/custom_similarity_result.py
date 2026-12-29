

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .money import Money


class CustomSimilarityResult(UniversalBaseModel):
    score: float = pydantic.Field()
    """
    How similar the input and output semantically, from 0.0 to 1.0, with 1.0 meaning the sentences are identical
    """

    passed: typing.Optional[bool] = pydantic.Field(default=None)
    """
    Passes if the cosine similarity crosses the threshold for the defined rule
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
