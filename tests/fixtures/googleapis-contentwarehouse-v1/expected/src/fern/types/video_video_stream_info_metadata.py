

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .video_file_frame_packing_arrangement import VideoFileFramePackingArrangement
from .video_video_stream_info_metadata_lut_attachments import VideoVideoStreamInfoMetadataLutAttachments


class VideoVideoStreamInfoMetadata(UniversalBaseModel):
    luts: typing.Optional[VideoVideoStreamInfoMetadataLutAttachments] = None
    video_fpa: typing_extensions.Annotated[
        typing.Optional[VideoFileFramePackingArrangement],
        FieldMetadata(alias="videoFpa"),
        pydantic.Field(alias="videoFpa", description="Information on Frame Packing arrangement"),
    ] = None
    """
    Information on Frame Packing arrangement
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
