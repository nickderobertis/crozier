

import datetime as dt
import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class PeopleUpdateItem(UniversalBaseModel):
    birth_date: typing_extensions.Annotated[
        typing.Optional[dt.date],
        FieldMetadata(alias="birthDate"),
        pydantic.Field(alias="birthDate", description="Person date of birth"),
    ] = None
    """
    Person date of birth
    """

    color: typing.Optional[str] = pydantic.Field(default=None)
    """
    Person color (hex)
    """

    feature_face_asset_id: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="featureFaceAssetId"),
        pydantic.Field(alias="featureFaceAssetId", description="Asset ID used for feature face thumbnail"),
    ] = None
    """
    Asset ID used for feature face thumbnail
    """

    id: str = pydantic.Field()
    """
    Person ID
    """

    is_favorite: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="isFavorite"),
        pydantic.Field(alias="isFavorite", description="Mark as favorite"),
    ] = None
    """
    Mark as favorite
    """

    is_hidden: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="isHidden"),
        pydantic.Field(alias="isHidden", description="Person visibility (hidden)"),
    ] = None
    """
    Person visibility (hidden)
    """

    name: typing.Optional[str] = pydantic.Field(default=None)
    """
    Person name
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
