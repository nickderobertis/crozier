

from __future__ import annotations

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel, update_forward_refs
from ..core.serialization import FieldMetadata
from .goodoc_bounding_box import GoodocBoundingBox
from .goodoc_label import GoodocLabel
from .goodoc_orientation_label import GoodocOrientationLabel
from .goodoc_paragraph_dropped_cap import GoodocParagraphDroppedCap
from .goodoc_paragraph_route import GoodocParagraphRoute
from .goodoc_rotated_bounding_box import GoodocRotatedBoundingBox


class GoodocParagraph(UniversalBaseModel):
    """
    Represents a paragraph of text in OCRed content.
    """

    box: typing_extensions.Annotated[
        typing.Optional[GoodocBoundingBox], FieldMetadata(alias="Box"), pydantic.Field(alias="Box")
    ] = None
    first_line_indent: typing_extensions.Annotated[
        typing.Optional[int], FieldMetadata(alias="FirstLineIndent"), pydantic.Field(alias="FirstLineIndent")
    ] = None
    label: typing_extensions.Annotated[
        typing.Optional[GoodocLabel], FieldMetadata(alias="Label"), pydantic.Field(alias="Label")
    ] = None
    left_indent: typing_extensions.Annotated[
        typing.Optional[int], FieldMetadata(alias="LeftIndent"), pydantic.Field(alias="LeftIndent")
    ] = None
    line_spacing: typing_extensions.Annotated[
        typing.Optional[int], FieldMetadata(alias="LineSpacing"), pydantic.Field(alias="LineSpacing")
    ] = None
    orientation_label: typing_extensions.Annotated[
        typing.Optional[GoodocOrientationLabel],
        FieldMetadata(alias="OrientationLabel"),
        pydantic.Field(
            alias="OrientationLabel",
            description="Which way is upright for this paragraph and what is the dominant reading order?",
        ),
    ] = None
    """
    Which way is upright for this paragraph and what is the dominant reading order?
    """

    right_indent: typing_extensions.Annotated[
        typing.Optional[int], FieldMetadata(alias="RightIndent"), pydantic.Field(alias="RightIndent")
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

    space_after: typing_extensions.Annotated[
        typing.Optional[int], FieldMetadata(alias="SpaceAfter"), pydantic.Field(alias="SpaceAfter")
    ] = None
    space_before: typing_extensions.Annotated[
        typing.Optional[int], FieldMetadata(alias="SpaceBefore"), pydantic.Field(alias="SpaceBefore")
    ] = None
    subsumed_paragraph_properties: typing_extensions.Annotated[
        typing.Optional[typing.List["GoodocParagraph"]],
        FieldMetadata(alias="SubsumedParagraphProperties"),
        pydantic.Field(
            alias="SubsumedParagraphProperties",
            description="If we merge any paragraphs into this one (through the MergeParagraphWithNext() interface in goodoc-editing.h), then we append the properties of the merged paragraph here, for debugging and to avoid losing any info. Note that the SubsumedParagraphProperties Paragraphs do not contain Routes.",
        ),
    ] = None
    """
    If we merge any paragraphs into this one (through the MergeParagraphWithNext() interface in goodoc-editing.h), then we append the properties of the merged paragraph here, for debugging and to avoid losing any info. Note that the SubsumedParagraphProperties Paragraphs do not contain Routes.
    """

    text_confidence: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="TextConfidence"),
        pydantic.Field(
            alias="TextConfidence",
            description="Paragraph text recognition confidence. Range depends on the algorithm but should be consistent in a given volume. 0 is bad, 100 is good.",
        ),
    ] = None
    """
    Paragraph text recognition confidence. Range depends on the algorithm but should be consistent in a given volume. 0 is bad, 100 is good.
    """

    width: typing_extensions.Annotated[
        typing.Optional[int], FieldMetadata(alias="Width"), pydantic.Field(alias="Width")
    ] = None
    alignment: typing.Optional[int] = None
    droppedcap: typing.Optional[GoodocParagraphDroppedCap] = None
    route: typing.Optional[typing.List[GoodocParagraphRoute]] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow


update_forward_refs(GoodocParagraph)
