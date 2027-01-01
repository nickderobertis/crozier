

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .identity_all_feature_states_mv_feature_option import IdentityAllFeatureStatesMvFeatureOption


class IdentityAllFeatureStatesMvFeatureStateValue(UniversalBaseModel):
    multivariate_feature_option: IdentityAllFeatureStatesMvFeatureOption
    percentage_allocation: float

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
