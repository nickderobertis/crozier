

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .goodoc_logical_entity import GoodocLogicalEntity


class GoodocSemanticLabelContentLinkInVolumeTarget(UniversalBaseModel):
    """
    For CAPTION or FOOTNOTE_POINTER or TOC_ENTRY or INDEX_ENTRY or CONTINUATION labels:
    """

    confidence: typing_extensions.Annotated[
        typing.Optional[float], FieldMetadata(alias="Confidence"), pydantic.Field(alias="Confidence")
    ] = None
    logical_entity: typing_extensions.Annotated[
        typing.Optional[GoodocLogicalEntity],
        FieldMetadata(alias="LogicalEntity"),
        pydantic.Field(
            alias="LogicalEntity",
            description="The CAPTION label typically targets the previous or the next Block. The FOOTNOTE_POINTER label typically targets a paragraph in a FOOTNOTE Block. TOC_ENTRY and INDEX_ENTRY labels are links that point to a different page within the volume. CONTINUATION labels also are links that point to a different page within the volume, or maybe even a particular block or paragraph.",
        ),
    ] = None
    """
    The CAPTION label typically targets the previous or the next Block. The FOOTNOTE_POINTER label typically targets a paragraph in a FOOTNOTE Block. TOC_ENTRY and INDEX_ENTRY labels are links that point to a different page within the volume. CONTINUATION labels also are links that point to a different page within the volume, or maybe even a particular block or paragraph.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
