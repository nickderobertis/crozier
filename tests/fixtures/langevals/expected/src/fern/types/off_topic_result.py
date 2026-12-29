

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .money import Money


class OffTopicResult(UniversalBaseModel):
    score: float = pydantic.Field()
    """
    Confidence level of the intent prediction
    """

    passed: typing.Optional[bool] = pydantic.Field(default=None)
    """
    Is the message concerning allowed topic
    """

    details: typing.Optional[str] = pydantic.Field(default=None)
    """
    Predicted intent of the message and the confidence
    """

    cost: typing.Optional[Money] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
