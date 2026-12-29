

import datetime as dt
import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .asset_response_dto import AssetResponseDto
from .memory_data_dto import MemoryDataDto
from .memory_type import MemoryType


class MemoryResponseDto(UniversalBaseModel):
    assets: typing.List[AssetResponseDto]
    created_at: typing_extensions.Annotated[
        dt.datetime, FieldMetadata(alias="createdAt"), pydantic.Field(alias="createdAt", description="Creation date")
    ]
    """
    Creation date
    """

    data: MemoryDataDto
    deleted_at: typing_extensions.Annotated[
        typing.Optional[dt.datetime],
        FieldMetadata(alias="deletedAt"),
        pydantic.Field(alias="deletedAt", description="Deletion date"),
    ] = None
    """
    Deletion date
    """

    hide_at: typing_extensions.Annotated[
        typing.Optional[dt.datetime],
        FieldMetadata(alias="hideAt"),
        pydantic.Field(alias="hideAt", description="Date when memory should be hidden"),
    ] = None
    """
    Date when memory should be hidden
    """

    id: str = pydantic.Field()
    """
    Memory ID
    """

    is_saved: typing_extensions.Annotated[
        bool, FieldMetadata(alias="isSaved"), pydantic.Field(alias="isSaved", description="Is memory saved")
    ]
    """
    Is memory saved
    """

    memory_at: typing_extensions.Annotated[
        dt.datetime, FieldMetadata(alias="memoryAt"), pydantic.Field(alias="memoryAt", description="Memory date")
    ]
    """
    Memory date
    """

    owner_id: typing_extensions.Annotated[
        str, FieldMetadata(alias="ownerId"), pydantic.Field(alias="ownerId", description="Owner user ID")
    ]
    """
    Owner user ID
    """

    seen_at: typing_extensions.Annotated[
        typing.Optional[dt.datetime],
        FieldMetadata(alias="seenAt"),
        pydantic.Field(alias="seenAt", description="Date when memory was seen"),
    ] = None
    """
    Date when memory was seen
    """

    show_at: typing_extensions.Annotated[
        typing.Optional[dt.datetime],
        FieldMetadata(alias="showAt"),
        pydantic.Field(alias="showAt", description="Date when memory should be shown"),
    ] = None
    """
    Date when memory should be shown
    """

    type: MemoryType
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
