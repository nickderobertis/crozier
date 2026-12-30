

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .video_content_search_ocr_text import VideoContentSearchOcrText
from .video_content_search_text_similarity_features import VideoContentSearchTextSimilarityFeatures


class VideoContentSearchCaptionLabelFeatures(UniversalBaseModel):
    """
    Contains timing and text for a given label.
    """

    aligned_ocr_texts: typing_extensions.Annotated[
        typing.Optional[typing.List[VideoContentSearchOcrText]],
        FieldMetadata(alias="alignedOcrTexts"),
        pydantic.Field(
            alias="alignedOcrTexts", description="OCR anchors with overlapping time-window with this anchor"
        ),
    ] = None
    """
    OCR anchors with overlapping time-window with this anchor
    """

    aligned_time: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="alignedTime"),
        pydantic.Field(
            alias="alignedTime",
            description="The time stamp in milliseconds for the reference text (e.g. description anchor time).",
        ),
    ] = None
    """
    The time stamp in milliseconds for the reference text (e.g. description anchor time).
    """

    context_text: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="contextText"),
        pydantic.Field(
            alias="contextText",
            description="Text around the aligned_time of a long duration, say [-15 minutes, +15 minutes]",
        ),
    ] = None
    """
    Text around the aligned_time of a long duration, say [-15 minutes, +15 minutes]
    """

    label_text: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="labelText"),
        pydantic.Field(alias="labelText", description="The main label text for the feature."),
    ] = None
    """
    The main label text for the feature.
    """

    text_similarity_features: typing_extensions.Annotated[
        typing.Optional[VideoContentSearchTextSimilarityFeatures],
        FieldMetadata(alias="textSimilarityFeatures"),
        pydantic.Field(alias="textSimilarityFeatures", description="Identified matching text by similarity."),
    ] = None
    """
    Identified matching text by similarity.
    """

    text_span_at_aligned_time: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="textSpanAtAlignedTime"),
        pydantic.Field(
            alias="textSpanAtAlignedTime", description="The text span in the passage starting from the aligned time."
        ),
    ] = None
    """
    The text span in the passage starting from the aligned time.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
