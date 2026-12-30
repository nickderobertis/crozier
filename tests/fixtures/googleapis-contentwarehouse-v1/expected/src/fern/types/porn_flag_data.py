

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .classifier_porn_query_stats import ClassifierPornQueryStats
from .classifier_porn_referrer_counts import ClassifierPornReferrerCounts
from .image_porn_debug_info import ImagePornDebugInfo
from .image_safesearch_content_ocr_annotation import ImageSafesearchContentOcrAnnotation
from .image_safesearch_content_offensive_symbol_detection import ImageSafesearchContentOffensiveSymbolDetection
from .safesearch_internal_image_signals import SafesearchInternalImageSignals


class PornFlagData(UniversalBaseModel):
    """
    A protocol buffer to store the url, referer and porn flag for a url. and an optional image score. Next available tag id: 51.
    """

    debug_info: typing_extensions.Annotated[
        typing.Optional[typing.List[ImagePornDebugInfo]],
        FieldMetadata(alias="debugInfo"),
        pydantic.Field(
            alias="debugInfo",
            description="DebugInfo stores debug information from the overall classifier. This allows for instance to update counters related to blacklisting without running the full classifier again.",
        ),
    ] = None
    """
    DebugInfo stores debug information from the overall classifier. This allows for instance to update counters related to blacklisting without running the full classifier again.
    """

    final_offensive_score: typing_extensions.Annotated[
        typing.Optional[float],
        FieldMetadata(alias="finalOffensiveScore"),
        pydantic.Field(
            alias="finalOffensiveScore",
            description="Final offensive score based on image salient terms and image OCR vulgar and offensive scores.",
        ),
    ] = None
    """
    Final offensive score based on image salient terms and image OCR vulgar and offensive scores.
    """

    final_violence_score: typing_extensions.Annotated[
        typing.Optional[float],
        FieldMetadata(alias="finalViolenceScore"),
        pydantic.Field(
            alias="finalViolenceScore",
            description="Final violence score based on some image signals (brain pixel score, co-clicked images violence score, navboost queries score, etc.).",
        ),
    ] = None
    """
    Final violence score based on some image signals (brain pixel score, co-clicked images violence score, navboost queries score, etc.).
    """

    final_violence_score_version: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="finalViolenceScoreVersion"),
        pydantic.Field(
            alias="finalViolenceScoreVersion",
            description="A string that indicates the version of SafeSearch classifier used to compute final_violence_score.",
        ),
    ] = None
    """
    A string that indicates the version of SafeSearch classifier used to compute final_violence_score.
    """

    internal_signals: typing_extensions.Annotated[
        typing.Optional[SafesearchInternalImageSignals],
        FieldMetadata(alias="internalSignals"),
        pydantic.Field(
            alias="internalSignals",
            description="A proto that stores SafeSearch internal signals that are not exported to clients. SafeSearch team does not provide any guarantees about the presence or the semantics of these signals in the future.",
        ),
    ] = None
    """
    A proto that stores SafeSearch internal signals that are not exported to clients. SafeSearch team does not provide any guarantees about the presence or the semantics of these signals in the future.
    """

    number_faces: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="numberFaces"),
        pydantic.Field(alias="numberFaces", description="number of faces"),
    ] = None
    """
    number of faces
    """

    ocr_annotation: typing_extensions.Annotated[
        typing.Optional[ImageSafesearchContentOcrAnnotation],
        FieldMetadata(alias="ocrAnnotation"),
        pydantic.Field(
            alias="ocrAnnotation",
            description="Information about image OCR text. For details see image/safesearch/content/public/ocr_annotation.proto.",
        ),
    ] = None
    """
    Information about image OCR text. For details see image/safesearch/content/public/ocr_annotation.proto.
    """

    ocr_vulgar_score: typing_extensions.Annotated[
        typing.Optional[float],
        FieldMetadata(alias="ocrVulgarScore"),
        pydantic.Field(alias="ocrVulgarScore", description="Vulgar score of the text found by OCR in the image."),
    ] = None
    """
    Vulgar score of the text found by OCR in the image.
    """

    offensive_symbol_detection: typing_extensions.Annotated[
        typing.Optional[ImageSafesearchContentOffensiveSymbolDetection],
        FieldMetadata(alias="offensiveSymbolDetection"),
        pydantic.Field(
            alias="offensiveSymbolDetection",
            description="QuimbyCongas-based detection of offensive symbols in the image (currently swastika and Nazi yellow badge).",
        ),
    ] = None
    """
    QuimbyCongas-based detection of offensive symbols in the image (currently swastika and Nazi yellow badge).
    """

    photodna_hash: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="photodnaHash"),
        pydantic.Field(
            alias="photodnaHash",
            description='Binary version of the PhotoDNA hash (144 bytes long). If not set (has_photodna_hash() == false) it means that it was not computed, if empty (has_photodna_hash() == true && photodna_hash() == "") it means that the computation failed (cannot be computed for images smaller than 50 x 50).',
        ),
    ] = None
    """
    Binary version of the PhotoDNA hash (144 bytes long). If not set (has_photodna_hash() == false) it means that it was not computed, if empty (has_photodna_hash() == true && photodna_hash() == "") it means that the computation failed (cannot be computed for images smaller than 50 x 50).
    """

    porn_with_high_confidence: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="pornWithHighConfidence"),
        pydantic.Field(
            alias="pornWithHighConfidence",
            description="This field is set to true when we are pretty confident that the image is porn (with higher precision than the img_porn_moderate restrict). In particular, it means that the image might be demoted for non-porn queries when SafeSearch is Off.",
        ),
    ] = None
    """
    This field is set to true when we are pretty confident that the image is porn (with higher precision than the img_porn_moderate restrict). In particular, it means that the image might be demoted for non-porn queries when SafeSearch is Off.
    """

    qbst_offensive_score: typing_extensions.Annotated[
        typing.Optional[float],
        FieldMetadata(alias="qbstOffensiveScore"),
        pydantic.Field(alias="qbstOffensiveScore", description="QBST-based image offensive score, Navboost based"),
    ] = None
    """
    QBST-based image offensive score, Navboost based
    """

    qbst_spoof_score: typing_extensions.Annotated[
        typing.Optional[float],
        FieldMetadata(alias="qbstSpoofScore"),
        pydantic.Field(
            alias="qbstSpoofScore",
            description="QBST-based image spoof score, Navboost based, unrelated to the pixel-based score in PornAnnotation.",
        ),
    ] = None
    """
    QBST-based image spoof score, Navboost based, unrelated to the pixel-based score in PornAnnotation.
    """

    query_stats: typing_extensions.Annotated[
        typing.Optional[ClassifierPornQueryStats],
        FieldMetadata(alias="queryStats"),
        pydantic.Field(
            alias="queryStats",
            description="Query statistics from Navboost logs. For more details see classifier/porn/proto/image_porn_classifier_signals.proto.",
        ),
    ] = None
    """
    Query statistics from Navboost logs. For more details see classifier/porn/proto/image_porn_classifier_signals.proto.
    """

    query_text_violence_score: typing_extensions.Annotated[
        typing.Optional[float],
        FieldMetadata(alias="queryTextViolenceScore"),
        pydantic.Field(alias="queryTextViolenceScore", description="Aggregated navboost query violence score."),
    ] = None
    """
    Aggregated navboost query violence score.
    """

    referer: typing.Optional[str] = pydantic.Field(default=None)
    """
    url of the referer page
    """

    referrer_counts: typing_extensions.Annotated[
        typing.Optional[ClassifierPornReferrerCounts],
        FieldMetadata(alias="referrerCounts"),
        pydantic.Field(
            alias="referrerCounts",
            description="Information about referrers and their porn classification. For details see classifier/porn/proto/image_porn_classifier_signals.proto.",
        ),
    ] = None
    """
    Information about referrers and their porn classification. For details see classifier/porn/proto/image_porn_classifier_signals.proto.
    """

    semantic_sexualization_score: typing_extensions.Annotated[
        typing.Optional[float],
        FieldMetadata(alias="semanticSexualizationScore"),
        pydantic.Field(
            alias="semanticSexualizationScore",
            description="Starburst-based score predicting sexualization level of the image.",
        ),
    ] = None
    """
    Starburst-based score predicting sexualization level of the image.
    """

    url: typing.Optional[str] = pydantic.Field(default=None)
    """
    url of the image
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
