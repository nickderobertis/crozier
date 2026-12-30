

import datetime as dt
import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .memory_type import MemoryType


class SyncMemoryV1(UniversalBaseModel):
    created_at: typing_extensions.Annotated[
        dt.datetime, FieldMetadata(alias="createdAt"), pydantic.Field(alias="createdAt", description="Created at")
    ]
    """
    Created at
    """

    data: typing.Dict[str, typing.Any] = pydantic.Field()
    """
    Data
    """

    deleted_at: typing_extensions.Annotated[
        typing.Optional[dt.datetime],
        FieldMetadata(alias="deletedAt"),
        pydantic.Field(alias="deletedAt", description="Deleted at"),
    ] = None
    """
    Deleted at
    """

    hide_at: typing_extensions.Annotated[
        typing.Optional[dt.datetime],
        FieldMetadata(alias="hideAt"),
        pydantic.Field(alias="hideAt", description="Hide at"),
    ] = None
    """
    Hide at
    """

    id: str = pydantic.Field()
    """
    Memory ID
    """

    is_saved: typing_extensions.Annotated[
        bool, FieldMetadata(alias="isSaved"), pydantic.Field(alias="isSaved", description="Is saved")
    ]
    """
    Is saved
    """

    memory_at: typing_extensions.Annotated[
        dt.datetime, FieldMetadata(alias="memoryAt"), pydantic.Field(alias="memoryAt", description="Memory at")
    ]
    """
    Memory at
    """

    owner_id: typing_extensions.Annotated[
        str, FieldMetadata(alias="ownerId"), pydantic.Field(alias="ownerId", description="Owner ID")
    ]
    """
    Owner ID
    """

    seen_at: typing_extensions.Annotated[
        typing.Optional[dt.datetime],
        FieldMetadata(alias="seenAt"),
        pydantic.Field(alias="seenAt", description="Seen at"),
    ] = None
    """
    Seen at
    """

    show_at: typing_extensions.Annotated[
        typing.Optional[dt.datetime],
        FieldMetadata(alias="showAt"),
        pydantic.Field(alias="showAt", description="Show at"),
    ] = None
    """
    Show at
    """

    type: MemoryType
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
