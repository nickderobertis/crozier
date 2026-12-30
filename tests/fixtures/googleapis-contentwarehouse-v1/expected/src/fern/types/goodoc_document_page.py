

from __future__ import annotations

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel, update_forward_refs
from ..core.serialization import FieldMetadata
from .goodoc_document_page_block import GoodocDocumentPageBlock
from .goodoc_document_page_merged_page_info import GoodocDocumentPageMergedPageInfo
from .goodoc_label import GoodocLabel
from .goodoc_summary_stats import GoodocSummaryStats


class GoodocDocumentPage(UniversalBaseModel):
    garbage_detector_change_list: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="GarbageDetectorChangeList"),
        pydantic.Field(
            alias="GarbageDetectorChangeList",
            description="If the garbage text detector was run, the changelist that the binary was sync'ed to (or -1 if unknown), and whether the settings had their production values (or false if unknown).",
        ),
    ] = None
    """
    If the garbage text detector was run, the changelist that the binary was sync'ed to (or -1 if unknown), and whether the settings had their production values (or false if unknown).
    """

    garbage_detector_was_production: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="GarbageDetectorWasProduction"),
        pydantic.Field(alias="GarbageDetectorWasProduction"),
    ] = None
    height: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="Height"),
        pydantic.Field(alias="Height", description="Height in pixels"),
    ] = None
    """
    Height in pixels
    """

    horizontal_dpi: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="HorizontalDpi"),
        pydantic.Field(alias="HorizontalDpi", description="Horizontal resolution in DPI."),
    ] = None
    """
    Horizontal resolution in DPI.
    """

    label: typing_extensions.Annotated[
        typing.Optional[GoodocLabel], FieldMetadata(alias="Label"), pydantic.Field(alias="Label")
    ] = None
    porn_score: typing_extensions.Annotated[
        typing.Optional[float],
        FieldMetadata(alias="PornScore"),
        pydantic.Field(
            alias="PornScore",
            description="Score of porn classifier from analyzing images on page. Note: This should be named porn_score, but we use PornScore as the name in order to be consistent with the rest of this proto.",
        ),
    ] = None
    """
    Score of porn classifier from analyzing images on page. Note: This should be named porn_score, but we use PornScore as the name in order to be consistent with the rest of this proto.
    """

    text_confidence: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="TextConfidence"),
        pydantic.Field(
            alias="TextConfidence",
            description="Page text recognition confidence. Range depends on the algorithm but should be consistent in a given volume. 0 is bad, 100 is good.",
        ),
    ] = None
    """
    Page text recognition confidence. Range depends on the algorithm but should be consistent in a given volume. 0 is bad, 100 is good.
    """

    vertical_dpi: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="VerticalDpi"),
        pydantic.Field(alias="VerticalDpi", description="Vertical resolution in DPI."),
    ] = None
    """
    Vertical resolution in DPI.
    """

    width: typing_extensions.Annotated[
        typing.Optional[int], FieldMetadata(alias="Width"), pydantic.Field(alias="Width", description="Width in pixels")
    ] = None
    """
    Width in pixels
    """

    block: typing.Optional[typing.List[GoodocDocumentPageBlock]] = None
    mergedpageinfo: typing.Optional[typing.List[GoodocDocumentPageMergedPageInfo]] = None
    post_ocr_confidence: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="postOcrConfidence"),
        pydantic.Field(
            alias="postOcrConfidence",
            description="Whether page-level text confidences and other summary data were computed by PostOcrUtils instead of the now-obsolete GarbageTextDetector",
        ),
    ] = None
    """
    Whether page-level text confidences and other summary data were computed by PostOcrUtils instead of the now-obsolete GarbageTextDetector
    """

    stats: typing.Optional[GoodocSummaryStats] = pydantic.Field(default=None)
    """
    Page level stats (font size, line spacing, etc.)
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow


update_forward_refs(GoodocDocumentPage)
