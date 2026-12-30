

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .example_word_count_result_status import ExampleWordCountResultStatus
from .money import Money


class ExampleWordCountResult(UniversalBaseModel):
    status: typing.Optional[ExampleWordCountResultStatus] = None
    score: float = pydantic.Field()
    """
    How many words are there in the output, split by space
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
