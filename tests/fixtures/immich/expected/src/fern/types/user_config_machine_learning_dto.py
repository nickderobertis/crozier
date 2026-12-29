

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .user_config_clip_dto import UserConfigClipDto
from .user_config_duplicate_detection_dto import UserConfigDuplicateDetectionDto
from .user_config_facial_recognition_dto import UserConfigFacialRecognitionDto
from .user_config_ocr_dto import UserConfigOcrDto


class UserConfigMachineLearningDto(UniversalBaseModel):
    clip: UserConfigClipDto
    duplicate_detection: typing_extensions.Annotated[
        UserConfigDuplicateDetectionDto,
        FieldMetadata(alias="duplicateDetection"),
        pydantic.Field(alias="duplicateDetection"),
    ]
    enabled: bool = pydantic.Field()
    """
    Enabled
    """

    facial_recognition: typing_extensions.Annotated[
        UserConfigFacialRecognitionDto,
        FieldMetadata(alias="facialRecognition"),
        pydantic.Field(alias="facialRecognition"),
    ]
    ocr: UserConfigOcrDto

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
