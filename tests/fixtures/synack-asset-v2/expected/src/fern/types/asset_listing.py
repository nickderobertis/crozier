

import datetime as dt
import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .listing_uid import ListingUid
from .scope import Scope
from .scope_rule import ScopeRule


class AssetListing(UniversalBaseModel):
    """
    Listings the asset is assigned to.
    """

    listing_uid: typing_extensions.Annotated[
        typing.Optional[ListingUid], FieldMetadata(alias="listingUid"), pydantic.Field(alias="listingUid")
    ] = None
    scope: typing.Optional[Scope] = None
    scope_rules: typing_extensions.Annotated[
        typing.Optional[typing.List[ScopeRule]],
        FieldMetadata(alias="scopeRules"),
        pydantic.Field(alias="scopeRules", description="Out of scope locations for this asset."),
    ] = None
    """
    Out of scope locations for this asset.
    """

    created_at: typing_extensions.Annotated[
        typing.Optional[dt.datetime],
        FieldMetadata(alias="createdAt"),
        pydantic.Field(
            alias="createdAt",
            description="Automatically set by the server to the time the listing asset association was created.",
        ),
    ] = None
    """
    Automatically set by the server to the time the listing asset association was created.
    """

    updated_at: typing_extensions.Annotated[
        typing.Optional[dt.datetime],
        FieldMetadata(alias="updatedAt"),
        pydantic.Field(
            alias="updatedAt",
            description="Automatically set by the server to the time the listing asset association is updated.",
        ),
    ] = None
    """
    Automatically set by the server to the time the listing asset association is updated.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
