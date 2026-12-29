

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .asset_group import AssetGroup


class Collection(UniversalBaseModel):
    """
    Collections Data Model
    """

    id: typing.Optional[str] = pydantic.Field(default=None)
    """
    Collection id
    """

    name: typing.Optional[str] = pydantic.Field(default=None)
    """
    Collection name
    """

    description: typing.Optional[str] = pydantic.Field(default=None)
    """
    Collection description
    """

    created_by: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="createdBy"),
        pydantic.Field(alias="createdBy", description="User who created the collection"),
    ] = None
    """
    User who created the collection
    """

    last_modified_by: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="lastModifiedBy"),
        pydantic.Field(alias="lastModifiedBy", description="User who last updated the collection "),
    ] = None
    """
    User who last updated the collection 
    """

    created_ts: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="createdTs"),
        pydantic.Field(alias="createdTs", description="Collection created date"),
    ] = None
    """
    Collection created date
    """

    last_modified_ts: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="lastModifiedTs"),
        pydantic.Field(alias="lastModifiedTs", description="Collection last updated date"),
    ] = None
    """
    Collection last updated date
    """

    asset_groups: typing_extensions.Annotated[
        typing.Optional[AssetGroup], FieldMetadata(alias="assetGroups"), pydantic.Field(alias="assetGroups")
    ] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
