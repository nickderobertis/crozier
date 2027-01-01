

from __future__ import annotations

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel, update_forward_refs
from .v1environment_document_response_segment import V1EnvironmentDocumentResponseSegment


class V1EnvironmentDocumentResponseProject(UniversalBaseModel):
    """
    Represents a Flagsmith project. For SDKs, this is mainly used to convey segment data.
    """

    segments: typing.List[V1EnvironmentDocumentResponseSegment]

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow


update_forward_refs(V1EnvironmentDocumentResponseProject)
