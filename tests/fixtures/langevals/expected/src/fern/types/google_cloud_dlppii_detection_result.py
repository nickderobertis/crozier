

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .money import Money


class GoogleCloudDlppiiDetectionResult(UniversalBaseModel):
    score: float = pydantic.Field()
    """
    Amount of PII detected, 0 means no PII detected
    """

    passed: typing.Optional[bool] = pydantic.Field(default=None)
    """
    If true then no PII was detected, if false then at least one PII was detected
    """

    details: typing.Optional[str] = pydantic.Field(default=None)
    """
    Short human-readable description of the result
    """

    cost: typing.Optional[Money] = None
    raw_response: typing.Dict[str, typing.Any]

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
