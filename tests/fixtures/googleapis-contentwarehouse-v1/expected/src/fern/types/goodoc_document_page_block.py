

from __future__ import annotations

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel, update_forward_refs
from ..core.serialization import FieldMetadata
from .goodoc_bounding_box import GoodocBoundingBox
from .goodoc_label import GoodocLabel
from .goodoc_orientation_label import GoodocOrientationLabel
from .goodoc_rotated_bounding_box import GoodocRotatedBoundingBox


class GoodocDocumentPageBlock(UniversalBaseModel):
    block_type: typing_extensions.Annotated[
        typing.Optional[int], FieldMetadata(alias="BlockType"), pydantic.Field(alias="BlockType")
    ] = None
    box: typing_extensions.Annotated[
        typing.Optional[GoodocBoundingBox], FieldMetadata(alias="Box"), pydantic.Field(alias="Box")
    ] = None
    label: typing_extensions.Annotated[
        typing.Optional[GoodocLabel], FieldMetadata(alias="Label"), pydantic.Field(alias="Label")
    ] = None
    orientation_label: typing_extensions.Annotated[
        typing.Optional[GoodocOrientationLabel],
        FieldMetadata(alias="OrientationLabel"),
        pydantic.Field(
            alias="OrientationLabel",
            description="Which way is upright for this block, and what is the reading order (applicable if there is text here).",
        ),
    ] = None
    """
    Which way is upright for this block, and what is the reading order (applicable if there is text here).
    """

    paragraph: typing_extensions.Annotated[
        typing.Optional[typing.List["GoodocParagraph"]],
        FieldMetadata(alias="Paragraph"),
        pydantic.Field(alias="Paragraph"),
    ] = None
    rotated_box: typing_extensions.Annotated[
        typing.Optional[GoodocRotatedBoundingBox],
        FieldMetadata(alias="RotatedBox"),
        pydantic.Field(
            alias="RotatedBox", description="If RotatedBox is set, Box must be set as well. See RotatedBoundingBox."
        ),
    ] = None
    """
    If RotatedBox is set, Box must be set as well. See RotatedBoundingBox.
    """

    text_confidence: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="TextConfidence"),
        pydantic.Field(
            alias="TextConfidence",
            description="Block text recognition confidence. Range depends on the algorithm but should be consistent in a given volume. 0 is bad, 100 is good.",
        ),
    ] = None
    """
    Block text recognition confidence. Range depends on the algorithm but should be consistent in a given volume. 0 is bad, 100 is good.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow


from .goodoc_paragraph import GoodocParagraph

update_forward_refs(GoodocDocumentPageBlock, GoodocParagraph=GoodocParagraph)
