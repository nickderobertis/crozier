

import typing

import pydantic
from ...core.pydantic_utilities import IS_PYDANTIC_V2
from ...types.marketplace_listing import MarketplaceListing
from ...types.marketplace_listing_version import MarketplaceListingVersion


class GetMarketplaceListingByIdResponse(MarketplaceListing):
    versions: typing.Optional[typing.List[MarketplaceListingVersion]] = None
    has_publishable_draft: typing.Optional[bool] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
