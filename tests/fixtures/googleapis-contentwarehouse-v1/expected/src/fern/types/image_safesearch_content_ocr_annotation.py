

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class ImageSafesearchContentOcrAnnotation(UniversalBaseModel):
    """
    A protocol buffer to store the OCR annotation. Next available tag id: 10.
    """

    ocr_annotation_version: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="ocrAnnotationVersion"),
        pydantic.Field(
            alias="ocrAnnotationVersion",
            description="A string that indicates the version of SafeSearch OCR annotation.",
        ),
    ] = None
    """
    A string that indicates the version of SafeSearch OCR annotation.
    """

    ocr_prominence_score: typing_extensions.Annotated[
        typing.Optional[float],
        FieldMetadata(alias="ocrProminenceScore"),
        pydantic.Field(
            alias="ocrProminenceScore",
            description="The score produced by Aksara geometry and spoof score. Describes the 'visibility' or 'importance' of the text on the image [0, 1]",
        ),
    ] = None
    """
    The score produced by Aksara geometry and spoof score. Describes the 'visibility' or 'importance' of the text on the image [0, 1]
    """

    porn_score: typing_extensions.Annotated[
        typing.Optional[float],
        FieldMetadata(alias="pornScore"),
        pydantic.Field(
            alias="pornScore", description="Image OCR racyness/pornyness, computed by porn query classifier."
        ),
    ] = None
    """
    Image OCR racyness/pornyness, computed by porn query classifier.
    """

    prominent_offensive_score: typing_extensions.Annotated[
        typing.Optional[float],
        FieldMetadata(alias="prominentOffensiveScore"),
        pydantic.Field(
            alias="prominentOffensiveScore", description="Same as offensive_score, but weighted by prominence."
        ),
    ] = None
    """
    Same as offensive_score, but weighted by prominence.
    """

    prominent_vulgar_score: typing_extensions.Annotated[
        typing.Optional[float],
        FieldMetadata(alias="prominentVulgarScore"),
        pydantic.Field(alias="prominentVulgarScore", description="Same as vulgar_score, but weighted by prominence."),
    ] = None
    """
    Same as vulgar_score, but weighted by prominence.
    """

    qbst_offensive_score: typing_extensions.Annotated[
        typing.Optional[float],
        FieldMetadata(alias="qbstOffensiveScore"),
        pydantic.Field(alias="qbstOffensiveScore", description="The score produced by offensive salient terms model."),
    ] = None
    """
    The score produced by offensive salient terms model.
    """

    vulgar_i18n_bit: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="vulgarI18nBit"),
        pydantic.Field(alias="vulgarI18nBit", description="Presence of i18n-recognized vulgar term in the OCR."),
    ] = None
    """
    Presence of i18n-recognized vulgar term in the OCR.
    """

    vulgar_score: typing_extensions.Annotated[
        typing.Optional[float],
        FieldMetadata(alias="vulgarScore"),
        pydantic.Field(alias="vulgarScore", description="Image OCR vulgarity, computed by vulgar query classifier."),
    ] = None
    """
    Image OCR vulgarity, computed by vulgar query classifier.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
