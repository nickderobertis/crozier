

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .money import Money


class AzureContentSafetyResult(UniversalBaseModel):
    score: float = pydantic.Field()
    """
    The severity level of the detected content from 0 to 7. A higher score indicates higher severity.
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
