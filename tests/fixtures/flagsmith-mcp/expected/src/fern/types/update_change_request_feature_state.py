

import datetime as dt
import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .feature_state_value import FeatureStateValue
from .multivariate_feature_state_value import MultivariateFeatureStateValue


class UpdateChangeRequestFeatureState(UniversalBaseModel):
    """
    Adds nested create feature
    """

    id: typing.Optional[int] = None
    feature: int
    feature_segment: typing.Optional[int] = None
    enabled: typing.Optional[bool] = None
    feature_state_value: typing.Optional[FeatureStateValue] = None
    multivariate_feature_state_values: typing.Optional[typing.List[MultivariateFeatureStateValue]] = None
    live_from: typing.Optional[dt.datetime] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
