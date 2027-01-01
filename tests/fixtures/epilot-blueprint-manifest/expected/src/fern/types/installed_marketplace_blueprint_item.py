

import datetime as dt
import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .blueprint_id import BlueprintId
from .caller_identity import CallerIdentity


class InstalledMarketplaceBlueprintItem(UniversalBaseModel):
    """
    Summary of an installed marketplace blueprint for version tracking
    """

    id: BlueprintId
    slug: str = pydantic.Field()
    """
    URL slug of the blueprint from the epilot marketplace
    """

    version: typing.Optional[str] = pydantic.Field(default=None)
    """
    Version of the installed blueprint
    """

    created_at: typing.Optional[dt.datetime] = None
    created_by: typing.Optional[CallerIdentity] = None
    updated_at: typing.Optional[dt.datetime] = None
    updated_by: typing.Optional[CallerIdentity] = None
    has_update_available: typing.Optional[bool] = pydantic.Field(default=None)
    """
    Whether a newer version is available in the marketplace
    """

    latest_marketplace_version: typing.Optional[str] = pydantic.Field(default=None)
    """
    The latest version available in the marketplace
    """

    installation_link: typing.Optional[str] = pydantic.Field(default=None)
    """
    URL to install/update the blueprint from the marketplace
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
