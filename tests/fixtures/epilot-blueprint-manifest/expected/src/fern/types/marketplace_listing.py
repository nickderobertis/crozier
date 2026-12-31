

import datetime as dt
import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .marketplace_listing_pricing_type import MarketplaceListingPricingType
from .marketplace_listing_status import MarketplaceListingStatus


class MarketplaceListing(UniversalBaseModel):
    id: str
    blueprint_id: str
    name: str
    slug: str
    logo: typing.Optional[str] = None
    documentation_url: typing.Optional[str] = None
    pricing_type: typing.Optional[MarketplaceListingPricingType] = None
    support_email: typing.Optional[str] = None
    portal_description: typing.Optional[str] = None
    teaser_name: typing.Optional[str] = None
    teaser_short_description: typing.Optional[str] = None
    teaser_thumbnail: typing.Optional[str] = None
    details_page_title: typing.Optional[str] = None
    details_page_description: typing.Optional[str] = None
    details_page_hero_image: typing.Optional[str] = None
    details_page_carousel: typing.Optional[typing.List[str]] = None
    resources_section_description: typing.Optional[str] = None
    resources_section_benefits_title: typing.Optional[str] = None
    resources_section_benefits_list: typing.Optional[str] = None
    resources_section_process_details: typing.Optional[str] = None
    partner: typing.Optional[str] = None
    partner_subtext: typing.Optional[str] = None
    partner_logo: typing.Optional[str] = None
    partner_website_link: typing.Optional[str] = None
    last_updated_on: typing.Optional[str] = None
    requires_customer_portal: typing.Optional[bool] = None
    process_details_section_title: typing.Optional[str] = None
    is_new_blueprint: typing.Optional[bool] = None
    available_in: typing.Optional[str] = None
    testimonials: typing.Optional[typing.List[str]] = None
    installation_link: typing.Optional[str] = None
    installation_slug: typing.Optional[str] = None
    demo_form_link: typing.Optional[str] = None
    order: typing.Optional[float] = None
    categories: typing.Optional[typing.List[str]] = None
    main_category: typing.Optional[typing.List[str]] = None
    status: MarketplaceListingStatus
    created_at: typing.Optional[dt.datetime] = None
    updated_at: typing.Optional[dt.datetime] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
