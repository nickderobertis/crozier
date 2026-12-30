

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .google_cloud_documentai_v1document_page_image_quality_scores_detected_defect import (
    GoogleCloudDocumentaiV1DocumentPageImageQualityScoresDetectedDefect,
)


class GoogleCloudDocumentaiV1DocumentPageImageQualityScores(UniversalBaseModel):
    """
    Image quality scores for the page image.
    """

    detected_defects: typing_extensions.Annotated[
        typing.Optional[typing.List[GoogleCloudDocumentaiV1DocumentPageImageQualityScoresDetectedDefect]],
        FieldMetadata(alias="detectedDefects"),
        pydantic.Field(alias="detectedDefects", description="A list of detected defects."),
    ] = None
    """
    A list of detected defects.
    """

    quality_score: typing_extensions.Annotated[
        typing.Optional[float],
        FieldMetadata(alias="qualityScore"),
        pydantic.Field(
            alias="qualityScore", description="The overall quality score. Range `[0, 1]` where `1` is perfect quality."
        ),
    ] = None
    """
    The overall quality score. Range `[0, 1]` where `1` is perfect quality.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
