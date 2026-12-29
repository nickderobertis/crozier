

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .admin_config_clip_dto import AdminConfigClipDto
from .admin_config_duplicate_detection_dto import AdminConfigDuplicateDetectionDto
from .admin_config_facial_recognition_dto import AdminConfigFacialRecognitionDto
from .admin_config_machine_learning_availability_checks_dto import AdminConfigMachineLearningAvailabilityChecksDto
from .admin_config_ocr_dto import AdminConfigOcrDto


class AdminConfigMachineLearningDto(UniversalBaseModel):
    availability_checks: typing_extensions.Annotated[
        AdminConfigMachineLearningAvailabilityChecksDto,
        FieldMetadata(alias="availabilityChecks"),
        pydantic.Field(alias="availabilityChecks"),
    ]
    clip: AdminConfigClipDto
    duplicate_detection: typing_extensions.Annotated[
        AdminConfigDuplicateDetectionDto,
        FieldMetadata(alias="duplicateDetection"),
        pydantic.Field(alias="duplicateDetection"),
    ]
    enabled: bool = pydantic.Field()
    """
    Enabled
    """

    facial_recognition: typing_extensions.Annotated[
        AdminConfigFacialRecognitionDto,
        FieldMetadata(alias="facialRecognition"),
        pydantic.Field(alias="facialRecognition"),
    ]
    ocr: AdminConfigOcrDto
    urls: typing.List[str] = pydantic.Field()
    """
    ML service URLs
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
