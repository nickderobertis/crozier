

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .queue_response_legacy_dto import QueueResponseLegacyDto


class QueuesResponseLegacyDto(UniversalBaseModel):
    background_task: typing_extensions.Annotated[
        QueueResponseLegacyDto, FieldMetadata(alias="backgroundTask"), pydantic.Field(alias="backgroundTask")
    ]
    backup_database: typing_extensions.Annotated[
        QueueResponseLegacyDto, FieldMetadata(alias="backupDatabase"), pydantic.Field(alias="backupDatabase")
    ]
    duplicate_detection: typing_extensions.Annotated[
        QueueResponseLegacyDto, FieldMetadata(alias="duplicateDetection"), pydantic.Field(alias="duplicateDetection")
    ]
    editor: QueueResponseLegacyDto
    face_detection: typing_extensions.Annotated[
        QueueResponseLegacyDto, FieldMetadata(alias="faceDetection"), pydantic.Field(alias="faceDetection")
    ]
    facial_recognition: typing_extensions.Annotated[
        QueueResponseLegacyDto, FieldMetadata(alias="facialRecognition"), pydantic.Field(alias="facialRecognition")
    ]
    integrity_check: typing_extensions.Annotated[
        QueueResponseLegacyDto, FieldMetadata(alias="integrityCheck"), pydantic.Field(alias="integrityCheck")
    ]
    library: QueueResponseLegacyDto
    metadata_extraction: typing_extensions.Annotated[
        QueueResponseLegacyDto, FieldMetadata(alias="metadataExtraction"), pydantic.Field(alias="metadataExtraction")
    ]
    migration: QueueResponseLegacyDto
    notifications: QueueResponseLegacyDto
    ocr: QueueResponseLegacyDto
    search: QueueResponseLegacyDto
    sidecar: QueueResponseLegacyDto
    smart_search: typing_extensions.Annotated[
        QueueResponseLegacyDto, FieldMetadata(alias="smartSearch"), pydantic.Field(alias="smartSearch")
    ]
    storage_template_migration: typing_extensions.Annotated[
        QueueResponseLegacyDto,
        FieldMetadata(alias="storageTemplateMigration"),
        pydantic.Field(alias="storageTemplateMigration"),
    ]
    thumbnail_generation: typing_extensions.Annotated[
        QueueResponseLegacyDto, FieldMetadata(alias="thumbnailGeneration"), pydantic.Field(alias="thumbnailGeneration")
    ]
    video_conversion: typing_extensions.Annotated[
        QueueResponseLegacyDto, FieldMetadata(alias="videoConversion"), pydantic.Field(alias="videoConversion")
    ]
    workflow: QueueResponseLegacyDto

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
