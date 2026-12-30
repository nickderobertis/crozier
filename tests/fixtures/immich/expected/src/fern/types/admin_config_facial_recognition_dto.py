

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class AdminConfigFacialRecognitionDto(UniversalBaseModel):
    enabled: bool = pydantic.Field()
    """
    Whether the task is enabled
    """

    max_distance: typing_extensions.Annotated[
        float,
        FieldMetadata(alias="maxDistance"),
        pydantic.Field(alias="maxDistance", description="Maximum distance threshold for face recognition"),
    ]
    """
    Maximum distance threshold for face recognition
    """

    min_faces: typing_extensions.Annotated[
        int,
        FieldMetadata(alias="minFaces"),
        pydantic.Field(alias="minFaces", description="Minimum number of faces required for recognition"),
    ]
    """
    Minimum number of faces required for recognition
    """

    min_score: typing_extensions.Annotated[
        float,
        FieldMetadata(alias="minScore"),
        pydantic.Field(alias="minScore", description="Minimum confidence score for face detection"),
    ]
    """
    Minimum confidence score for face detection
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
