

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .media_index_video_core_signals import MediaIndexVideoCoreSignals
from .media_index_video_frames import MediaIndexVideoFrames


class VideoPerDocData(UniversalBaseModel):
    core_signals: typing_extensions.Annotated[
        typing.Optional[MediaIndexVideoCoreSignals],
        FieldMetadata(alias="coreSignals"),
        pydantic.Field(alias="coreSignals"),
    ] = None
    frames: typing.Optional[MediaIndexVideoFrames] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
