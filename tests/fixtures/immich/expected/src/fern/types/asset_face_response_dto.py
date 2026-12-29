

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .person_response_dto import PersonResponseDto
from .source_type import SourceType


class AssetFaceResponseDto(UniversalBaseModel):
    """
    Asset face with person
    """

    bounding_box_x1: typing_extensions.Annotated[
        int,
        FieldMetadata(alias="boundingBoxX1"),
        pydantic.Field(alias="boundingBoxX1", description="Bounding box X1 coordinate"),
    ]
    """
    Bounding box X1 coordinate
    """

    bounding_box_x2: typing_extensions.Annotated[
        int,
        FieldMetadata(alias="boundingBoxX2"),
        pydantic.Field(alias="boundingBoxX2", description="Bounding box X2 coordinate"),
    ]
    """
    Bounding box X2 coordinate
    """

    bounding_box_y1: typing_extensions.Annotated[
        int,
        FieldMetadata(alias="boundingBoxY1"),
        pydantic.Field(alias="boundingBoxY1", description="Bounding box Y1 coordinate"),
    ]
    """
    Bounding box Y1 coordinate
    """

    bounding_box_y2: typing_extensions.Annotated[
        int,
        FieldMetadata(alias="boundingBoxY2"),
        pydantic.Field(alias="boundingBoxY2", description="Bounding box Y2 coordinate"),
    ]
    """
    Bounding box Y2 coordinate
    """

    id: str = pydantic.Field()
    """
    Face ID
    """

    image_height: typing_extensions.Annotated[
        int,
        FieldMetadata(alias="imageHeight"),
        pydantic.Field(alias="imageHeight", description="Image height in pixels"),
    ]
    """
    Image height in pixels
    """

    image_width: typing_extensions.Annotated[
        int, FieldMetadata(alias="imageWidth"), pydantic.Field(alias="imageWidth", description="Image width in pixels")
    ]
    """
    Image width in pixels
    """

    person: typing.Optional[PersonResponseDto] = None
    source_type: typing_extensions.Annotated[
        typing.Optional[SourceType], FieldMetadata(alias="sourceType"), pydantic.Field(alias="sourceType")
    ] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
