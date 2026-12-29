

import datetime as dt
import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class SyncAssetFaceV3(UniversalBaseModel):
    asset_id: typing_extensions.Annotated[
        str, FieldMetadata(alias="assetId"), pydantic.Field(alias="assetId", description="Asset ID")
    ]
    """
    Asset ID
    """

    bounding_box_x1: typing_extensions.Annotated[
        int, FieldMetadata(alias="boundingBoxX1"), pydantic.Field(alias="boundingBoxX1", description="Bounding box X1")
    ]
    """
    Bounding box X1
    """

    bounding_box_x2: typing_extensions.Annotated[
        int, FieldMetadata(alias="boundingBoxX2"), pydantic.Field(alias="boundingBoxX2", description="Bounding box X2")
    ]
    """
    Bounding box X2
    """

    bounding_box_y1: typing_extensions.Annotated[
        int, FieldMetadata(alias="boundingBoxY1"), pydantic.Field(alias="boundingBoxY1", description="Bounding box Y1")
    ]
    """
    Bounding box Y1
    """

    bounding_box_y2: typing_extensions.Annotated[
        int, FieldMetadata(alias="boundingBoxY2"), pydantic.Field(alias="boundingBoxY2", description="Bounding box Y2")
    ]
    """
    Bounding box Y2
    """

    deleted_at: typing_extensions.Annotated[
        typing.Optional[dt.datetime],
        FieldMetadata(alias="deletedAt"),
        pydantic.Field(alias="deletedAt", description="Face deleted at"),
    ] = None
    """
    Face deleted at
    """

    id: str = pydantic.Field()
    """
    Asset face ID
    """

    image_height: typing_extensions.Annotated[
        int, FieldMetadata(alias="imageHeight"), pydantic.Field(alias="imageHeight", description="Image height")
    ]
    """
    Image height
    """

    image_width: typing_extensions.Annotated[
        int, FieldMetadata(alias="imageWidth"), pydantic.Field(alias="imageWidth", description="Image width")
    ]
    """
    Image width
    """

    is_visible: typing_extensions.Annotated[
        bool,
        FieldMetadata(alias="isVisible"),
        pydantic.Field(alias="isVisible", description="Is the face visible in the asset"),
    ]
    """
    Is the face visible in the asset
    """

    person_id: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="personId"), pydantic.Field(alias="personId", description="Person ID")
    ] = None
    """
    Person ID
    """

    source_type: typing_extensions.Annotated[
        str, FieldMetadata(alias="sourceType"), pydantic.Field(alias="sourceType", description="Source type")
    ]
    """
    Source type
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
