

import datetime as dt
import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class LibraryResponseDto(UniversalBaseModel):
    asset_count: typing_extensions.Annotated[
        int, FieldMetadata(alias="assetCount"), pydantic.Field(alias="assetCount", description="Number of assets")
    ]
    """
    Number of assets
    """

    created_at: typing_extensions.Annotated[
        dt.datetime, FieldMetadata(alias="createdAt"), pydantic.Field(alias="createdAt", description="Creation date")
    ]
    """
    Creation date
    """

    exclusion_patterns: typing_extensions.Annotated[
        typing.List[str],
        FieldMetadata(alias="exclusionPatterns"),
        pydantic.Field(alias="exclusionPatterns", description="Exclusion patterns"),
    ]
    """
    Exclusion patterns
    """

    id: str = pydantic.Field()
    """
    Library ID
    """

    import_paths: typing_extensions.Annotated[
        typing.List[str],
        FieldMetadata(alias="importPaths"),
        pydantic.Field(alias="importPaths", description="Import paths"),
    ]
    """
    Import paths
    """

    name: str = pydantic.Field()
    """
    Library name
    """

    owner_id: typing_extensions.Annotated[
        str, FieldMetadata(alias="ownerId"), pydantic.Field(alias="ownerId", description="Owner user ID")
    ]
    """
    Owner user ID
    """

    refreshed_at: typing_extensions.Annotated[
        typing.Optional[dt.datetime],
        FieldMetadata(alias="refreshedAt"),
        pydantic.Field(alias="refreshedAt", description="Last refresh date"),
    ] = None
    """
    Last refresh date
    """

    updated_at: typing_extensions.Annotated[
        dt.datetime, FieldMetadata(alias="updatedAt"), pydantic.Field(alias="updatedAt", description="Last update date")
    ]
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
