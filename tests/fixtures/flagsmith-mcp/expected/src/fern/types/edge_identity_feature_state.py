

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .edge_identity_feature_state_feature_state_value import EdgeIdentityFeatureStateFeatureStateValue
from .edge_multivariate_feature_state_value import EdgeMultivariateFeatureStateValue


class EdgeIdentityFeatureState(UniversalBaseModel):
    feature_state_value: typing.Optional[EdgeIdentityFeatureStateFeatureStateValue] = pydantic.Field(default=None)
    """
    Feature state value (string, integer, or boolean)
    """

    feature: int = pydantic.Field()
    """
    Feature ID
    """

    multivariate_feature_state_values: typing.Optional[typing.List[EdgeMultivariateFeatureStateValue]] = None
    enabled: typing.Optional[bool] = None
    featurestate_uuid: typing.Optional[str] = None
    identity_uuid: typing.Optional[str] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
