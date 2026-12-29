

import datetime as dt
import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class SyncStackV1(UniversalBaseModel):
    created_at: typing_extensions.Annotated[
        dt.datetime, FieldMetadata(alias="createdAt"), pydantic.Field(alias="createdAt", description="Created at")
    ]
    """
    Created at
    """

    id: str = pydantic.Field()
    """
    Stack ID
    """

    owner_id: typing_extensions.Annotated[
        str, FieldMetadata(alias="ownerId"), pydantic.Field(alias="ownerId", description="Owner ID")
    ]
    """
    Owner ID
    """

    primary_asset_id: typing_extensions.Annotated[
        str,
        FieldMetadata(alias="primaryAssetId"),
        pydantic.Field(alias="primaryAssetId", description="Primary asset ID"),
    ]
    """
    Primary asset ID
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
