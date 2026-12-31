

from __future__ import annotations

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel, update_forward_refs
from .v1environment_document_response_feature_state import V1EnvironmentDocumentResponseFeatureState
from .v1environment_document_response_identity_override import V1EnvironmentDocumentResponseIdentityOverride
from .v1environment_document_response_project import V1EnvironmentDocumentResponseProject


class V1EnvironmentDocumentResponse(UniversalBaseModel):
    """
    `/api/v1/environment-documents/` response.

    Powers Flagsmith SDK's local evaluation mode.
    """

    api_key: str
    feature_states: typing.List[V1EnvironmentDocumentResponseFeatureState]
    identity_overrides: typing.List[V1EnvironmentDocumentResponseIdentityOverride]
    name: str
    project: V1EnvironmentDocumentResponseProject

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow


update_forward_refs(V1EnvironmentDocumentResponse)
