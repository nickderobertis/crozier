

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class VideoContentSearchOcrVideoFeature(UniversalBaseModel):
    """
    Features for video level info.
    """

    average_text_area_ratio: typing_extensions.Annotated[
        typing.Optional[float],
        FieldMetadata(alias="averageTextAreaRatio"),
        pydantic.Field(
            alias="averageTextAreaRatio",
            description="Average text area ratio throughout video frames. Text area ratio for a frame is defined by sum(text area) / image area.",
        ),
    ] = None
    """
    Average text area ratio throughout video frames. Text area ratio for a frame is defined by sum(text area) / image area.
    """

    cluster_id_to_frame_size: typing_extensions.Annotated[
        typing.Optional[typing.Dict[str, int]],
        FieldMetadata(alias="clusterIdToFrameSize"),
        pydantic.Field(alias="clusterIdToFrameSize", description="Cluster id to the num of frames in each cluster."),
    ] = None
    """
    Cluster id to the num of frames in each cluster.
    """

    duration_in_ms: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="durationInMs"),
        pydantic.Field(alias="durationInMs", description="Total time of this video in milliseconds."),
    ] = None
    """
    Total time of this video in milliseconds.
    """

    lang_id_detected_language: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="langIdDetectedLanguage"),
        pydantic.Field(
            alias="langIdDetectedLanguage",
            description="Video level detected language by lang id, aggregated from each frame.",
        ),
    ] = None
    """
    Video level detected language by lang id, aggregated from each frame.
    """

    num_clusters: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="numClusters"),
        pydantic.Field(alias="numClusters", description="The number of ShotInfo clusters."),
    ] = None
    """
    The number of ShotInfo clusters.
    """

    num_frames: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="numFrames"),
        pydantic.Field(alias="numFrames", description="The number of video frames contained in ShotInfo cluster."),
    ] = None
    """
    The number of video frames contained in ShotInfo cluster.
    """

    ocr_detected_language: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="ocrDetectedLanguage"),
        pydantic.Field(
            alias="ocrDetectedLanguage", description="Video level detected language, aggregated from each frame."
        ),
    ] = None
    """
    Video level detected language, aggregated from each frame.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
