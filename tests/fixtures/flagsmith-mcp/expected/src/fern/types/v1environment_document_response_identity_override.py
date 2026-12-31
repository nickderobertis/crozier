

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .v1environment_document_response_feature_state import V1EnvironmentDocumentResponseFeatureState


class V1EnvironmentDocumentResponseIdentityOverride(UniversalBaseModel):
    """
    Represents an identity override, defining feature states specific to an identity.
    """

    identifier: str
    identity_features: typing.List[V1EnvironmentDocumentResponseFeatureState]

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
