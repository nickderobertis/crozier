

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .video_video_stream_info_metadata_lut_attachments_lut3d import VideoVideoStreamInfoMetadataLutAttachmentsLut3D


class VideoVideoStreamInfoMetadataLutAttachments(UniversalBaseModel):
    """
    An attached 3D look up table
    """

    lut: typing.Optional[typing.List[VideoVideoStreamInfoMetadataLutAttachmentsLut3D]] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
