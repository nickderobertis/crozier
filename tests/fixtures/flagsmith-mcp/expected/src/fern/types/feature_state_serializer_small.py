

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .feature_state_serializer_small_feature_state_value import FeatureStateSerializerSmallFeatureStateValue


class FeatureStateSerializerSmall(UniversalBaseModel):
    id: typing.Optional[int] = None
    feature_state_value: typing.Optional[FeatureStateSerializerSmallFeatureStateValue] = None
    environment: typing.Optional[int] = None
    identity: typing.Optional[int] = None
    feature_segment: typing.Optional[int] = None
    enabled: typing.Optional[bool] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
