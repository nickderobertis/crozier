

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .feature_mv_options_values_response_control_value import FeatureMvOptionsValuesResponseControlValue
from .multivariate_option_values import MultivariateOptionValues


class FeatureMvOptionsValuesResponse(UniversalBaseModel):
    control_value: typing.Optional[FeatureMvOptionsValuesResponseControlValue] = None
    options: typing.List[MultivariateOptionValues]

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
