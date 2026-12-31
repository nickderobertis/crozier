

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .identity_all_feature_states_mv_feature_option_value import IdentityAllFeatureStatesMvFeatureOptionValue


class IdentityAllFeatureStatesMvFeatureOption(UniversalBaseModel):
    value: typing.Optional[IdentityAllFeatureStatesMvFeatureOptionValue] = pydantic.Field(default=None)
    """
    Can be any of the following types: integer, boolean, string.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
