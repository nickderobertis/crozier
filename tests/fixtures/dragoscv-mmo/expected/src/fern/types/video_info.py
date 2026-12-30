

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2
from ..core.serialization import FieldMetadata
from .video_file import VideoFile


class VideoInfo(VideoFile):
    has_sidecar: typing_extensions.Annotated[
        bool, FieldMetadata(alias="hasSidecar"), pydantic.Field(alias="hasSidecar")
    ]

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
