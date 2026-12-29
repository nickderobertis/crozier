

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class UserConfigFacialRecognitionDto(UniversalBaseModel):
    enabled: bool = pydantic.Field()
    """
    Whether the task is enabled
    """

    min_faces: typing_extensions.Annotated[
        int,
        FieldMetadata(alias="minFaces"),
        pydantic.Field(alias="minFaces", description="Minimum number of faces required for recognition"),
    ]
    """
    Minimum number of faces required for recognition
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
