

import datetime as dt
import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .album_response_dto import AlbumResponseDto
from .asset_response_dto import AssetResponseDto
from .shared_link_type import SharedLinkType


class SharedLinkResponseDto(UniversalBaseModel):
    """
    Shared link response
    """

    album: typing.Optional[AlbumResponseDto] = None
    allow_download: typing_extensions.Annotated[
        bool, FieldMetadata(alias="allowDownload"), pydantic.Field(alias="allowDownload", description="Allow downloads")
    ]
    """
    Allow downloads
    """

    allow_upload: typing_extensions.Annotated[
        bool, FieldMetadata(alias="allowUpload"), pydantic.Field(alias="allowUpload", description="Allow uploads")
    ]
    """
    Allow uploads
    """

    assets: typing.List[AssetResponseDto]
    created_at: typing_extensions.Annotated[
        dt.datetime, FieldMetadata(alias="createdAt"), pydantic.Field(alias="createdAt", description="Creation date")
    ]
    """
    Creation date
    """

    description: typing.Optional[str] = pydantic.Field(default=None)
    """
    Link description
    """

    expires_at: typing_extensions.Annotated[
        typing.Optional[dt.datetime],
        FieldMetadata(alias="expiresAt"),
        pydantic.Field(alias="expiresAt", description="Expiration date"),
    ] = None
    """
    Expiration date
    """

    id: str = pydantic.Field()
    """
    Shared link ID
    """

    key: str = pydantic.Field()
    """
    Encryption key (base64url)
    """

    password: typing.Optional[str] = pydantic.Field(default=None)
    """
    Has password
    """

    show_metadata: typing_extensions.Annotated[
        bool, FieldMetadata(alias="showMetadata"), pydantic.Field(alias="showMetadata", description="Show metadata")
    ]
    """
    Show metadata
    """

    slug: typing.Optional[str] = pydantic.Field(default=None)
    """
    Custom URL slug
    """

    type: SharedLinkType
    user_id: typing_extensions.Annotated[
        str, FieldMetadata(alias="userId"), pydantic.Field(alias="userId", description="Owner user ID")
    ]
    """
    Owner user ID
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
