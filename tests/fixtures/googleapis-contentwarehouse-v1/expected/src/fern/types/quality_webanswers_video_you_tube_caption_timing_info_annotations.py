

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .quality_webanswers_video_you_tube_caption_timing_info_annotations_instance import (
    QualityWebanswersVideoYouTubeCaptionTimingInfoAnnotationsInstance,
)


class QualityWebanswersVideoYouTubeCaptionTimingInfoAnnotations(UniversalBaseModel):
    """
    YouTube caption timing information for http://go/video-answers.
    """

    duration_ms: typing_extensions.Annotated[
        typing.Optional[int], FieldMetadata(alias="durationMs"), pydantic.Field(alias="durationMs")
    ] = None
    instances: typing.Optional[typing.List[QualityWebanswersVideoYouTubeCaptionTimingInfoAnnotationsInstance]] = None
    uploader_name: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="uploaderName"), pydantic.Field(alias="uploaderName")
    ] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
