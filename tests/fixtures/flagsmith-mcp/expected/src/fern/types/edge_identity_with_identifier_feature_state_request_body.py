

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .edge_identity_with_identifier_feature_state_request_body_feature import (
    EdgeIdentityWithIdentifierFeatureStateRequestBodyFeature,
)
from .edge_identity_with_identifier_feature_state_request_body_feature_state_value import (
    EdgeIdentityWithIdentifierFeatureStateRequestBodyFeatureStateValue,
)
from .edge_multivariate_feature_state_value import EdgeMultivariateFeatureStateValue


class EdgeIdentityWithIdentifierFeatureStateRequestBody(UniversalBaseModel):
    feature_state_value: typing.Optional[EdgeIdentityWithIdentifierFeatureStateRequestBodyFeatureStateValue] = (
        pydantic.Field(default=None)
    )
    """
    Feature state value (string, integer, or boolean)
    """

    feature: EdgeIdentityWithIdentifierFeatureStateRequestBodyFeature = pydantic.Field()
    """
    Feature identifier (ID or name)
    """

    multivariate_feature_state_values: typing.Optional[typing.List[EdgeMultivariateFeatureStateValue]] = None
    enabled: typing.Optional[bool] = None
    featurestate_uuid: typing.Optional[str] = None
    identity_uuid: typing.Optional[str] = None
    identifier: str

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
