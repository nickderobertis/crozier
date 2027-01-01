

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .feature_external_resource_type_enum import FeatureExternalResourceTypeEnum


class FeatureExternalResource(UniversalBaseModel):
    id: typing.Optional[int] = None
    url: str
    type: FeatureExternalResourceTypeEnum
    metadata: typing.Optional[typing.Any] = None
    feature: int

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
