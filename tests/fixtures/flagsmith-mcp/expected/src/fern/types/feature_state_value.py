

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .feature_state_value_type import FeatureStateValueType


class FeatureStateValue(UniversalBaseModel):
    type: typing.Optional[FeatureStateValueType] = None
    string_value: typing.Optional[str] = None
    integer_value: typing.Optional[int] = None
    boolean_value: typing.Optional[bool] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
