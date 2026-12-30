

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .image_safesearch_content_brain_porn_annotation import ImageSafesearchContentBrainPornAnnotation


class ImageRepositoryAnimatedImagePerdocData(UniversalBaseModel):
    """
    Additional animated image data stored in perdoc (ImageData); will only be stored for animated images.
    """

    aggregated_porn_scores: typing_extensions.Annotated[
        typing.Optional[ImageSafesearchContentBrainPornAnnotation],
        FieldMetadata(alias="aggregatedPornScores"),
        pydantic.Field(
            alias="aggregatedPornScores",
            description="Aggregated porn scores for animated images. Aggregated using max sampling rate / max duration. Note the plan is to fold these scores into existing summarized scores, for cases where these scores are available. See tracking bug b/63580795.",
        ),
    ] = None
    """
    Aggregated porn scores for animated images. Aggregated using max sampling rate / max duration. Note the plan is to fold these scores into existing summarized scores, for cases where these scores are available. See tracking bug b/63580795.
    """

    duration_ms: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="durationMs"),
        pydantic.Field(alias="durationMs", description="Total duration of animation, in ms."),
    ] = None
    """
    Total duration of animation, in ms.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
