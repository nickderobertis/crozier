

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .v1environment_document_response_feature import V1EnvironmentDocumentResponseFeature
from .v1environment_document_response_feature_segment import V1EnvironmentDocumentResponseFeatureSegment
from .v1environment_document_response_feature_state_feature_state_value import (
    V1EnvironmentDocumentResponseFeatureStateFeatureStateValue,
)
from .v1environment_document_response_multivariate_feature_state_value import (
    V1EnvironmentDocumentResponseMultivariateFeatureStateValue,
)


class V1EnvironmentDocumentResponseFeatureState(UniversalBaseModel):
    """
    Used to define the state of a feature for an environment, segment overrides, and identity overrides.
    """

    feature: V1EnvironmentDocumentResponseFeature
    enabled: bool
    feature_state_value: typing.Optional[V1EnvironmentDocumentResponseFeatureStateFeatureStateValue] = None
    featurestate_uuid: str
    feature_segment: typing.Optional[V1EnvironmentDocumentResponseFeatureSegment] = None
    multivariate_feature_state_values: typing.List[V1EnvironmentDocumentResponseMultivariateFeatureStateValue]

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
