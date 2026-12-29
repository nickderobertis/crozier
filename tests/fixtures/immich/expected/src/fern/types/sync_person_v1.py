

import datetime as dt
import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class SyncPersonV1(UniversalBaseModel):
    birth_date: typing_extensions.Annotated[
        typing.Optional[dt.datetime],
        FieldMetadata(alias="birthDate"),
        pydantic.Field(alias="birthDate", description="Birth date"),
    ] = None
    """
    Birth date
    """

    color: typing.Optional[str] = pydantic.Field(default=None)
    """
    Color
    """

    created_at: typing_extensions.Annotated[
        dt.datetime, FieldMetadata(alias="createdAt"), pydantic.Field(alias="createdAt", description="Created at")
    ]
    """
    Created at
    """

    face_asset_id: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="faceAssetId"),
        pydantic.Field(alias="faceAssetId", description="Face asset ID"),
    ] = None
    """
    Face asset ID
    """

    id: str = pydantic.Field()
    """
    Person ID
    """

    is_favorite: typing_extensions.Annotated[
        bool, FieldMetadata(alias="isFavorite"), pydantic.Field(alias="isFavorite", description="Is favorite")
    ]
    """
    Is favorite
    """

    is_hidden: typing_extensions.Annotated[
        bool, FieldMetadata(alias="isHidden"), pydantic.Field(alias="isHidden", description="Is hidden")
    ]
    """
    Is hidden
    """

    name: str = pydantic.Field()
    """
    Person name
    """

    owner_id: typing_extensions.Annotated[
        str, FieldMetadata(alias="ownerId"), pydantic.Field(alias="ownerId", description="Owner ID")
    ]
    """
    Owner ID
    """

    updated_at: typing_extensions.Annotated[
        dt.datetime, FieldMetadata(alias="updatedAt"), pydantic.Field(alias="updatedAt", description="Updated at")
    ]
    """
    Updated at
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
