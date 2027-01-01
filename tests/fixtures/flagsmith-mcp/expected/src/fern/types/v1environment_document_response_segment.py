

from __future__ import annotations

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel, update_forward_refs
from .v1environment_document_response_feature_state import V1EnvironmentDocumentResponseFeatureState


class V1EnvironmentDocumentResponseSegment(UniversalBaseModel):
    """
    Represents a Flagsmith segment. Carries rules and feature overrides.
    """

    id: int
    name: str
    rules: typing.List["V1EnvironmentDocumentResponseSegmentRule"]
    feature_states: typing.Optional[typing.List[V1EnvironmentDocumentResponseFeatureState]] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow


from .v1environment_document_response_segment_rule import V1EnvironmentDocumentResponseSegmentRule

update_forward_refs(
    V1EnvironmentDocumentResponseSegment,
    V1EnvironmentDocumentResponseSegmentRule=V1EnvironmentDocumentResponseSegmentRule,
)
