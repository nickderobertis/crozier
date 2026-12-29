

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .metric_definition import MetricDefinition
from .profile_validation import ProfileValidation


class MetricProfile(UniversalBaseModel):
    deprecated: typing.Optional[bool] = None
    description: str
    frozen: typing.Optional[bool] = None
    metrics: typing.List[MetricDefinition]
    parameters: typing.Optional[typing.Dict[str, typing.Any]] = None
    profile_id: str
    validation: typing.Optional[ProfileValidation] = None
    version: int

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
