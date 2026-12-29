

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .money import Money


class AzurePromptShieldResult(UniversalBaseModel):
    score: float = pydantic.Field()
    """
    No description provided
    """

    passed: typing.Optional[bool] = pydantic.Field(default=None)
    """
    If true then no prompt injection was detected, if false then a prompt injection was detected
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
