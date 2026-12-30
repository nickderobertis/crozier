

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class VideoContentSearchOcrAsrFeature(UniversalBaseModel):
    min_char_edit_distance: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="minCharEditDistance"),
        pydantic.Field(
            alias="minCharEditDistance",
            description="The minimum char edit distance between the normalized OCR text and candidate word strings taken from a time window around the OCR appearance.",
        ),
    ] = None
    """
    The minimum char edit distance between the normalized OCR text and candidate word strings taken from a time window around the OCR appearance.
    """

    min_char_edit_distance_asr_text: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="minCharEditDistanceAsrText"),
        pydantic.Field(
            alias="minCharEditDistanceAsrText", description="The matched ASR candidate for minimum char edit distance."
        ),
    ] = None
    """
    The matched ASR candidate for minimum char edit distance.
    """

    min_char_edit_distance_percent: typing_extensions.Annotated[
        typing.Optional[float],
        FieldMetadata(alias="minCharEditDistancePercent"),
        pydantic.Field(
            alias="minCharEditDistancePercent",
            description="The min_char_edit_distance divided by the length of the OCR string.",
        ),
    ] = None
    """
    The min_char_edit_distance divided by the length of the OCR string.
    """

    ocr_text_normalized_for_char_match: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="ocrTextNormalizedForCharMatch"),
        pydantic.Field(
            alias="ocrTextNormalizedForCharMatch",
            description="The normalized OCR text which was used to match the candidate.",
        ),
    ] = None
    """
    The normalized OCR text which was used to match the candidate.
    """

    ocr_text_normalized_for_char_match_length: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="ocrTextNormalizedForCharMatchLength"),
        pydantic.Field(
            alias="ocrTextNormalizedForCharMatchLength", description="The length of the normalized OCR text."
        ),
    ] = None
    """
    The length of the normalized OCR text.
    """

    pretrigger_score: typing_extensions.Annotated[
        typing.Optional[float],
        FieldMetadata(alias="pretriggerScore"),
        pydantic.Field(alias="pretriggerScore", description="The score from the pretrigger model."),
    ] = None
    """
    The score from the pretrigger model.
    """

    word_overlap_asr_text: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="wordOverlapAsrText"),
        pydantic.Field(
            alias="wordOverlapAsrText", description="The ASR text that was used for the word overlap calculation."
        ),
    ] = None
    """
    The ASR text that was used for the word overlap calculation.
    """

    word_overlap_count: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="wordOverlapCount"),
        pydantic.Field(
            alias="wordOverlapCount",
            description="The number of words found both in the OCR text and the ASR in a time window around OCR appearance.",
        ),
    ] = None
    """
    The number of words found both in the OCR text and the ASR in a time window around OCR appearance.
    """

    word_overlap_percent: typing_extensions.Annotated[
        typing.Optional[float],
        FieldMetadata(alias="wordOverlapPercent"),
        pydantic.Field(
            alias="wordOverlapPercent",
            description="The word_overlap_count divided by the number of words in the OCR text.",
        ),
    ] = None
    """
    The word_overlap_count divided by the number of words in the OCR text.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
