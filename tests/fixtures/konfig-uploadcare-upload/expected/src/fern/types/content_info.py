

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .content_info_mime import ContentInfoMime
from .schemas_image_info import SchemasImageInfo
from .video_info import VideoInfo


class ContentInfo(UniversalBaseModel):
    """
    Information about file content.
    """

    mime: typing.Optional[ContentInfoMime] = pydantic.Field(default=None)
    """
    MIME type.
    """

    image: typing.Optional[SchemasImageInfo] = None
    video: typing.Optional[VideoInfo] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
