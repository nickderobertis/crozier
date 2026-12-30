

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .media_index_video_centroid import MediaIndexVideoCentroid
from .media_index_video_frame import MediaIndexVideoFrame


class MediaIndexVideoCoreSignals(UniversalBaseModel):
    """
    Core signals for video content corpus which will be fetched for every query. If a signal is required only for a subset of search queries then it should be added as a separate field in the schema.
    """

    centroid: typing.Optional[MediaIndexVideoCentroid] = None
    video_frames: typing_extensions.Annotated[
        typing.Optional[typing.List[MediaIndexVideoFrame]],
        FieldMetadata(alias="videoFrames"),
        pydantic.Field(alias="videoFrames"),
    ] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
