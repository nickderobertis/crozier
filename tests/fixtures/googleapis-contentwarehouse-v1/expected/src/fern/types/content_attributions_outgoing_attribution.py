

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .content_attributions_outgoing_attribution_best_evidence_type import (
    ContentAttributionsOutgoingAttributionBestEvidenceType,
)


class ContentAttributionsOutgoingAttribution(UniversalBaseModel):
    """
    This is a copy of quality_contra::SelectedAttribution::SelectedInfo. The url is converted to docid and other fields are copied directly.
    """

    best_evidence_type: typing_extensions.Annotated[
        typing.Optional[ContentAttributionsOutgoingAttributionBestEvidenceType],
        FieldMetadata(alias="bestEvidenceType"),
        pydantic.Field(alias="bestEvidenceType"),
    ] = None
    docid: typing.Optional[str] = None
    properties: typing.Optional[int] = None
    usable_for_clustering: typing_extensions.Annotated[
        typing.Optional[bool], FieldMetadata(alias="usableForClustering"), pydantic.Field(alias="usableForClustering")
    ] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
