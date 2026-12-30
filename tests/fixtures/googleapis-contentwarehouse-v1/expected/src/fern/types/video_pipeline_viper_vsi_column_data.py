

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .video_pipeline_viper_vsi_column_data_vsi_stats import VideoPipelineViperVsiColumnDataVsiStats
from .video_video_stream_info import VideoVideoStreamInfo


class VideoPipelineViperVsiColumnData(UniversalBaseModel):
    info: typing.Optional[VideoVideoStreamInfo] = None
    input_read_time: typing_extensions.Annotated[
        typing.Optional[float],
        FieldMetadata(alias="inputReadTime"),
        pydantic.Field(alias="inputReadTime", description="Total time taken in seconds to read the input"),
    ] = None
    """
    Total time taken in seconds to read the input
    """

    partial_file: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="partialFile"),
        pydantic.Field(alias="partialFile", description="Was the VSI computed on a partial file ?"),
    ] = None
    """
    Was the VSI computed on a partial file ?
    """

    total_vsi_time: typing_extensions.Annotated[
        typing.Optional[float],
        FieldMetadata(alias="totalVsiTime"),
        pydantic.Field(
            alias="totalVsiTime", description="Total time (of all attempts) taken in seconds to compute VSI"
        ),
    ] = None
    """
    Total time (of all attempts) taken in seconds to compute VSI
    """

    vsi_stats: typing_extensions.Annotated[
        typing.Optional[typing.List[VideoPipelineViperVsiColumnDataVsiStats]],
        FieldMetadata(alias="vsiStats"),
        pydantic.Field(alias="vsiStats"),
    ] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
