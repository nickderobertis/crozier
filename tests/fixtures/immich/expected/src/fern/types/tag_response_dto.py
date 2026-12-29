

import datetime as dt
import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class TagResponseDto(UniversalBaseModel):
    color: typing.Optional[str] = pydantic.Field(default=None)
    """
    Tag color (hex)
    """

    created_at: typing_extensions.Annotated[
        dt.datetime, FieldMetadata(alias="createdAt"), pydantic.Field(alias="createdAt", description="Creation date")
    ]
    """
    Creation date
    """

    id: str = pydantic.Field()
    """
    Tag ID
    """

    name: str = pydantic.Field()
    """
    Tag name
    """

    parent_id: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="parentId"),
        pydantic.Field(alias="parentId", description="Parent tag ID"),
    ] = None
    """
    Parent tag ID
    """

    updated_at: typing_extensions.Annotated[
        dt.datetime, FieldMetadata(alias="updatedAt"), pydantic.Field(alias="updatedAt", description="Last update date")
    ]
    """
    Last update date
    """

    value: str = pydantic.Field()
    """
    Tag value (full path)
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
