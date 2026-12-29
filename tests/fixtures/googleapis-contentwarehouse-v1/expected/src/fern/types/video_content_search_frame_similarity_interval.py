

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class VideoContentSearchFrameSimilarityInterval(UniversalBaseModel):
    """
    Frame-level similarities info for each topic for an interval of frames.
    """

    frame_similarity: typing_extensions.Annotated[
        typing.Optional[typing.List[float]],
        FieldMetadata(alias="frameSimilarity"),
        pydantic.Field(
            alias="frameSimilarity",
            description="The similarity between this topic and starburst features for frames in [frames[frame_level_starburst_start_index], frames[frame_level_starburst_start_index + len(frame_similarity)].",
        ),
    ] = None
    """
    The similarity between this topic and starburst features for frames in [frames[frame_level_starburst_start_index], frames[frame_level_starburst_start_index + len(frame_similarity)].
    """

    frames_end_timestamp_ms: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="framesEndTimestampMs"),
        pydantic.Field(
            alias="framesEndTimestampMs",
            description="Timestamp in milliseconds for the last frame in this frame interval.",
        ),
    ] = None
    """
    Timestamp in milliseconds for the last frame in this frame interval.
    """

    frames_starburst_start_index: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="framesStarburstStartIndex"),
        pydantic.Field(
            alias="framesStarburstStartIndex",
            description="The index of the first frame within this interval of similar frames. VideoMultimodalTopicFeatures.frame_starburst_data.",
        ),
    ] = None
    """
    The index of the first frame within this interval of similar frames. VideoMultimodalTopicFeatures.frame_starburst_data.
    """

    frames_start_timestamp_ms: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="framesStartTimestampMs"),
        pydantic.Field(
            alias="framesStartTimestampMs",
            description="Timestamp in milliseconds for the first frame in this frame interval.",
        ),
    ] = None
    """
    Timestamp in milliseconds for the first frame in this frame interval.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
