

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .admin_config_job_settings_dto import AdminConfigJobSettingsDto


class AdminConfigJobDto(UniversalBaseModel):
    background_task: typing_extensions.Annotated[
        AdminConfigJobSettingsDto, FieldMetadata(alias="backgroundTask"), pydantic.Field(alias="backgroundTask")
    ]
    editor: AdminConfigJobSettingsDto
    face_detection: typing_extensions.Annotated[
        AdminConfigJobSettingsDto, FieldMetadata(alias="faceDetection"), pydantic.Field(alias="faceDetection")
    ]
    integrity_check: typing_extensions.Annotated[
        AdminConfigJobSettingsDto, FieldMetadata(alias="integrityCheck"), pydantic.Field(alias="integrityCheck")
    ]
    library: AdminConfigJobSettingsDto
    metadata_extraction: typing_extensions.Annotated[
        AdminConfigJobSettingsDto, FieldMetadata(alias="metadataExtraction"), pydantic.Field(alias="metadataExtraction")
    ]
    migration: AdminConfigJobSettingsDto
    notifications: AdminConfigJobSettingsDto
    ocr: AdminConfigJobSettingsDto
    search: AdminConfigJobSettingsDto
    sidecar: AdminConfigJobSettingsDto
    smart_search: typing_extensions.Annotated[
        AdminConfigJobSettingsDto, FieldMetadata(alias="smartSearch"), pydantic.Field(alias="smartSearch")
    ]
    thumbnail_generation: typing_extensions.Annotated[
        AdminConfigJobSettingsDto,
        FieldMetadata(alias="thumbnailGeneration"),
        pydantic.Field(alias="thumbnailGeneration"),
    ]
    video_conversion: typing_extensions.Annotated[
        AdminConfigJobSettingsDto, FieldMetadata(alias="videoConversion"), pydantic.Field(alias="videoConversion")
    ]
    workflow: AdminConfigJobSettingsDto

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
