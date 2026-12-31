

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .encode_settings_status import EncodeSettingsStatus
from .naming_assessment import NamingAssessment
from .unique_id_status import UniqueIdStatus
from .video_bitrate_assessment import VideoBitrateAssessment


class ReleaseAssessments(UniversalBaseModel):
    media_info_encode_settings: typing_extensions.Annotated[
        EncodeSettingsStatus,
        FieldMetadata(alias="MediaInfoEncodeSettings"),
        pydantic.Field(alias="MediaInfoEncodeSettings"),
    ]
    media_info_unique_id: typing_extensions.Annotated[
        UniqueIdStatus, FieldMetadata(alias="MediaInfoUniqueID"), pydantic.Field(alias="MediaInfoUniqueID")
    ]
    naming: typing_extensions.Annotated[NamingAssessment, FieldMetadata(alias="Naming"), pydantic.Field(alias="Naming")]
    video_bitrate: typing_extensions.Annotated[
        VideoBitrateAssessment, FieldMetadata(alias="VideoBitrate"), pydantic.Field(alias="VideoBitrate")
    ]

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
