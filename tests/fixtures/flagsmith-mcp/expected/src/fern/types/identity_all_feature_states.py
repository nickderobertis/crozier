

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .identity_all_feature_states_feature import IdentityAllFeatureStatesFeature
from .identity_all_feature_states_feature_state_value import IdentityAllFeatureStatesFeatureStateValue
from .identity_all_feature_states_mv_feature_state_value import IdentityAllFeatureStatesMvFeatureStateValue
from .identity_all_feature_states_segment import IdentityAllFeatureStatesSegment


class IdentityAllFeatureStates(UniversalBaseModel):
    feature: IdentityAllFeatureStatesFeature
    enabled: bool
    feature_state_value: typing.Optional[IdentityAllFeatureStatesFeatureStateValue] = pydantic.Field(default=None)
    """
    Can be any of the following types: integer, boolean, string.
    """

    overridden_by: typing.Optional[str] = pydantic.Field(default=None)
    """
    One of: null, 'SEGMENT', 'IDENTITY'.
    """

    segment: typing.Optional[IdentityAllFeatureStatesSegment] = None
    multivariate_feature_state_values: typing.List[IdentityAllFeatureStatesMvFeatureStateValue]

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
