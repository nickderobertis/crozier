

import datetime as dt
import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class PersonResponseDto(UniversalBaseModel):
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

    id: str = pydantic.Field()
    """
    Person ID
    """

    is_favorite: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="isFavorite"),
        pydantic.Field(alias="isFavorite", description="Is favorite"),
    ] = None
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

    thumbnail_path: typing_extensions.Annotated[
        str, FieldMetadata(alias="thumbnailPath"), pydantic.Field(alias="thumbnailPath", description="Thumbnail path")
    ]
    """
    Thumbnail path
    """

    updated_at: typing_extensions.Annotated[
        typing.Optional[dt.datetime],
        FieldMetadata(alias="updatedAt"),
        pydantic.Field(alias="updatedAt", description="Last update date"),
    ] = None
    """
    Last update date
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
