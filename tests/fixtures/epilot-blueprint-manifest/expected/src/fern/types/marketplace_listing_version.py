

import datetime as dt
import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .marketplace_listing_version_status import MarketplaceListingVersionStatus


class MarketplaceListingVersion(UniversalBaseModel):
    id: str
    listing_id: str
    status: MarketplaceListingVersionStatus
    version_name: typing.Optional[str] = None
    draft_label: str
    update_note: typing.Optional[str] = None
    resources: typing.Optional[typing.List[typing.Dict[str, typing.Any]]] = None
    required_features: typing.Optional[typing.List[str]] = None
    recommended_apps: typing.Optional[typing.List[str]] = None
    created_at: dt.datetime
    published_at: typing.Optional[dt.datetime] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
