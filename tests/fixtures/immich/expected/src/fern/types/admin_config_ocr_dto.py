

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class AdminConfigOcrDto(UniversalBaseModel):
    enabled: bool = pydantic.Field()
    """
    Whether the task is enabled
    """

    max_resolution: typing_extensions.Annotated[
        int,
        FieldMetadata(alias="maxResolution"),
        pydantic.Field(alias="maxResolution", description="Maximum resolution for OCR processing"),
    ]
    """
    Maximum resolution for OCR processing
    """

    min_detection_score: typing_extensions.Annotated[
        float,
        FieldMetadata(alias="minDetectionScore"),
        pydantic.Field(alias="minDetectionScore", description="Minimum confidence score for text detection"),
    ]
    """
    Minimum confidence score for text detection
    """

    min_recognition_score: typing_extensions.Annotated[
        float,
        FieldMetadata(alias="minRecognitionScore"),
        pydantic.Field(alias="minRecognitionScore", description="Minimum confidence score for text recognition"),
    ]
    """
    Minimum confidence score for text recognition
    """

    model_name: typing_extensions.Annotated[
        str, FieldMetadata(alias="modelName"), pydantic.Field(alias="modelName", description="Name of the model to use")
    ]
    """
    Name of the model to use
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
