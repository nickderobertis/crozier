

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .money import Money


class CustomLlmBooleanResult(UniversalBaseModel):
    score: float = pydantic.Field()
    """
    Returns 1 if LLM evaluates it as true, 0 if as false
    """

    passed: typing.Optional[bool] = pydantic.Field(default=None)
    """
    The veredict given by the LLM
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
