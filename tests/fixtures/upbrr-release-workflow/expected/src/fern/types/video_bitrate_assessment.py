

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .video_bitrate_status import VideoBitrateStatus


class VideoBitrateAssessment(UniversalBaseModel):
    bits_per_second: typing_extensions.Annotated[
        int, FieldMetadata(alias="BitsPerSecond"), pydantic.Field(alias="BitsPerSecond")
    ]
    status: typing_extensions.Annotated[
        VideoBitrateStatus, FieldMetadata(alias="Status"), pydantic.Field(alias="Status")
    ]

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
