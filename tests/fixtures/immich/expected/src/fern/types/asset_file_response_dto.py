

import datetime as dt
import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .asset_file_type import AssetFileType


class AssetFileResponseDto(UniversalBaseModel):
    created_at: typing_extensions.Annotated[
        dt.datetime, FieldMetadata(alias="createdAt"), pydantic.Field(alias="createdAt", description="Creation date")
    ]
    """
    Creation date
    """

    id: str = pydantic.Field()
    """
    Asset file ID
    """

    is_edited: typing_extensions.Annotated[
        bool,
        FieldMetadata(alias="isEdited"),
        pydantic.Field(alias="isEdited", description="The file was generated from an edit"),
    ]
    """
    The file was generated from an edit
    """

    is_progressive: typing_extensions.Annotated[
        bool,
        FieldMetadata(alias="isProgressive"),
        pydantic.Field(alias="isProgressive", description="The file is a progressively encoded JPEG"),
    ]
    """
    The file is a progressively encoded JPEG
    """

    is_transparent: typing_extensions.Annotated[
        bool,
        FieldMetadata(alias="isTransparent"),
        pydantic.Field(alias="isTransparent", description="The file is transparent"),
    ]
    """
    The file is transparent
    """

    path: str = pydantic.Field()
    """
    File path
    """

    type: AssetFileType
    updated_at: typing_extensions.Annotated[
        dt.datetime, FieldMetadata(alias="updatedAt"), pydantic.Field(alias="updatedAt", description="Update date")
    ]
    """
    Update date
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
