

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.marketplace_listing import MarketplaceListing
from .raw_client import AsyncRawMarketplaceListingsClient, RawMarketplaceListingsClient
from .types.get_marketplace_listing_by_id_response import GetMarketplaceListingByIdResponse
from .types.get_marketplace_listing_response import GetMarketplaceListingResponse
from .types.list_marketplace_listings_response import ListMarketplaceListingsResponse
from .types.marketplace_listing_update_pricing_type import MarketplaceListingUpdatePricingType


OMIT = typing.cast(typing.Any, ...)


class MarketplaceListingsClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawMarketplaceListingsClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawMarketplaceListingsClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawMarketplaceListingsClient
        """
        return self._raw_client

    def get_marketplace_listing(
        self, blueprint_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> GetMarketplaceListingResponse:
        """
        Get marketplace listing for a blueprint including all versions

        Parameters
        ----------
        blueprint_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        GetMarketplaceListingResponse
            Marketplace listing with versions

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.marketplace_listings.get_marketplace_listing(
            blueprint_id="blueprint_id",
        )
        """
        _response = self._raw_client.get_marketplace_listing(blueprint_id, request_options=request_options)
        return _response.data

    def create_marketplace_listing(
        self,
        blueprint_id: str,
        *,
        name: str,
        slug: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> MarketplaceListing:
        """
        Create a marketplace listing for a blueprint. Returns 409 if one already exists.

        Parameters
        ----------
        blueprint_id : str

        name : str

        slug : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        MarketplaceListing
            Marketplace listing created

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.marketplace_listings.create_marketplace_listing(
            blueprint_id="blueprint_id",
            name="name",
        )
        """
        _response = self._raw_client.create_marketplace_listing(
            blueprint_id, name=name, slug=slug, request_options=request_options
        )
        return _response.data

    def list_marketplace_listings(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> ListMarketplaceListingsResponse:
        """
        List all marketplace listings for the authenticated organization

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ListMarketplaceListingsResponse
            List of marketplace listings

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.marketplace_listings.list_marketplace_listings()
        """
        _response = self._raw_client.list_marketplace_listings(request_options=request_options)
        return _response.data

    def get_marketplace_listing_by_id(
        self, listing_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> GetMarketplaceListingByIdResponse:
        """
        Get marketplace listing by listing ID including all versions

        Parameters
        ----------
        listing_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        GetMarketplaceListingByIdResponse
            Marketplace listing with versions

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.marketplace_listings.get_marketplace_listing_by_id(
            listing_id="listing_id",
        )
        """
        _response = self._raw_client.get_marketplace_listing_by_id(listing_id, request_options=request_options)
        return _response.data

    def delete_marketplace_listing(
        self, listing_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> None:
        """
        Delete listing and all versions

        Parameters
        ----------
        listing_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.marketplace_listings.delete_marketplace_listing(
            listing_id="listing_id",
        )
        """
        _response = self._raw_client.delete_marketplace_listing(listing_id, request_options=request_options)
        return _response.data

    def update_marketplace_listing(
        self,
        listing_id: str,
        *,
        name: typing.Optional[str] = OMIT,
        slug: typing.Optional[str] = OMIT,
        logo: typing.Optional[str] = OMIT,
        documentation_url: typing.Optional[str] = OMIT,
        pricing_type: typing.Optional[MarketplaceListingUpdatePricingType] = OMIT,
        support_email: typing.Optional[str] = OMIT,
        portal_description: typing.Optional[str] = OMIT,
        teaser_name: typing.Optional[str] = OMIT,
        teaser_short_description: typing.Optional[str] = OMIT,
        teaser_thumbnail: typing.Optional[str] = OMIT,
        details_page_title: typing.Optional[str] = OMIT,
        details_page_description: typing.Optional[str] = OMIT,
        details_page_hero_image: typing.Optional[str] = OMIT,
        details_page_carousel: typing.Optional[typing.Sequence[str]] = OMIT,
        resources_section_description: typing.Optional[str] = OMIT,
        resources_section_benefits_title: typing.Optional[str] = OMIT,
        resources_section_benefits_list: typing.Optional[str] = OMIT,
        resources_section_process_details: typing.Optional[str] = OMIT,
        partner: typing.Optional[str] = OMIT,
        partner_subtext: typing.Optional[str] = OMIT,
        partner_logo: typing.Optional[str] = OMIT,
        partner_website_link: typing.Optional[str] = OMIT,
        last_updated_on: typing.Optional[str] = OMIT,
        requires_customer_portal: typing.Optional[bool] = OMIT,
        process_details_section_title: typing.Optional[str] = OMIT,
        is_new_blueprint: typing.Optional[bool] = OMIT,
        available_in: typing.Optional[str] = OMIT,
        testimonials: typing.Optional[typing.Sequence[str]] = OMIT,
        installation_link: typing.Optional[str] = OMIT,
        installation_slug: typing.Optional[str] = OMIT,
        demo_form_link: typing.Optional[str] = OMIT,
        order: typing.Optional[float] = OMIT,
        categories: typing.Optional[typing.Sequence[str]] = OMIT,
        main_category: typing.Optional[typing.Sequence[str]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> MarketplaceListing:
        """
        Update listing-level fields

        Parameters
        ----------
        listing_id : str

        name : typing.Optional[str]

        slug : typing.Optional[str]

        logo : typing.Optional[str]

        documentation_url : typing.Optional[str]

        pricing_type : typing.Optional[MarketplaceListingUpdatePricingType]

        support_email : typing.Optional[str]

        portal_description : typing.Optional[str]

        teaser_name : typing.Optional[str]

        teaser_short_description : typing.Optional[str]

        teaser_thumbnail : typing.Optional[str]

        details_page_title : typing.Optional[str]

        details_page_description : typing.Optional[str]

        details_page_hero_image : typing.Optional[str]

        details_page_carousel : typing.Optional[typing.Sequence[str]]

        resources_section_description : typing.Optional[str]

        resources_section_benefits_title : typing.Optional[str]

        resources_section_benefits_list : typing.Optional[str]

        resources_section_process_details : typing.Optional[str]

        partner : typing.Optional[str]

        partner_subtext : typing.Optional[str]

        partner_logo : typing.Optional[str]

        partner_website_link : typing.Optional[str]

        last_updated_on : typing.Optional[str]

        requires_customer_portal : typing.Optional[bool]

        process_details_section_title : typing.Optional[str]

        is_new_blueprint : typing.Optional[bool]

        available_in : typing.Optional[str]

        testimonials : typing.Optional[typing.Sequence[str]]

        installation_link : typing.Optional[str]

        installation_slug : typing.Optional[str]

        demo_form_link : typing.Optional[str]

        order : typing.Optional[float]

        categories : typing.Optional[typing.Sequence[str]]

        main_category : typing.Optional[typing.Sequence[str]]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        MarketplaceListing
            Updated marketplace listing

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.marketplace_listings.update_marketplace_listing(
            listing_id="listing_id",
        )
        """
        _response = self._raw_client.update_marketplace_listing(
            listing_id,
            name=name,
            slug=slug,
            logo=logo,
            documentation_url=documentation_url,
            pricing_type=pricing_type,
            support_email=support_email,
            portal_description=portal_description,
            teaser_name=teaser_name,
            teaser_short_description=teaser_short_description,
            teaser_thumbnail=teaser_thumbnail,
            details_page_title=details_page_title,
            details_page_description=details_page_description,
            details_page_hero_image=details_page_hero_image,
            details_page_carousel=details_page_carousel,
            resources_section_description=resources_section_description,
            resources_section_benefits_title=resources_section_benefits_title,
            resources_section_benefits_list=resources_section_benefits_list,
            resources_section_process_details=resources_section_process_details,
            partner=partner,
            partner_subtext=partner_subtext,
            partner_logo=partner_logo,
            partner_website_link=partner_website_link,
            last_updated_on=last_updated_on,
            requires_customer_portal=requires_customer_portal,
            process_details_section_title=process_details_section_title,
            is_new_blueprint=is_new_blueprint,
            available_in=available_in,
            testimonials=testimonials,
            installation_link=installation_link,
            installation_slug=installation_slug,
            demo_form_link=demo_form_link,
            order=order,
            categories=categories,
            main_category=main_category,
            request_options=request_options,
        )
        return _response.data


class AsyncMarketplaceListingsClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawMarketplaceListingsClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawMarketplaceListingsClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawMarketplaceListingsClient
        """
        return self._raw_client

    async def get_marketplace_listing(
        self, blueprint_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> GetMarketplaceListingResponse:
        """
        Get marketplace listing for a blueprint including all versions

        Parameters
        ----------
        blueprint_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        GetMarketplaceListingResponse
            Marketplace listing with versions

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.marketplace_listings.get_marketplace_listing(
                blueprint_id="blueprint_id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_marketplace_listing(blueprint_id, request_options=request_options)
        return _response.data

    async def create_marketplace_listing(
        self,
        blueprint_id: str,
        *,
        name: str,
        slug: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> MarketplaceListing:
        """
        Create a marketplace listing for a blueprint. Returns 409 if one already exists.

        Parameters
        ----------
        blueprint_id : str

        name : str

        slug : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        MarketplaceListing
            Marketplace listing created

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.marketplace_listings.create_marketplace_listing(
                blueprint_id="blueprint_id",
                name="name",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.create_marketplace_listing(
            blueprint_id, name=name, slug=slug, request_options=request_options
        )
        return _response.data

    async def list_marketplace_listings(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> ListMarketplaceListingsResponse:
        """
        List all marketplace listings for the authenticated organization

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ListMarketplaceListingsResponse
            List of marketplace listings

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.marketplace_listings.list_marketplace_listings()


        asyncio.run(main())
        """
        _response = await self._raw_client.list_marketplace_listings(request_options=request_options)
        return _response.data

    async def get_marketplace_listing_by_id(
        self, listing_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> GetMarketplaceListingByIdResponse:
        """
        Get marketplace listing by listing ID including all versions

        Parameters
        ----------
        listing_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        GetMarketplaceListingByIdResponse
            Marketplace listing with versions

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.marketplace_listings.get_marketplace_listing_by_id(
                listing_id="listing_id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_marketplace_listing_by_id(listing_id, request_options=request_options)
        return _response.data

    async def delete_marketplace_listing(
        self, listing_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> None:
        """
        Delete listing and all versions

        Parameters
        ----------
        listing_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.marketplace_listings.delete_marketplace_listing(
                listing_id="listing_id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.delete_marketplace_listing(listing_id, request_options=request_options)
        return _response.data

    async def update_marketplace_listing(
        self,
        listing_id: str,
        *,
        name: typing.Optional[str] = OMIT,
        slug: typing.Optional[str] = OMIT,
        logo: typing.Optional[str] = OMIT,
        documentation_url: typing.Optional[str] = OMIT,
        pricing_type: typing.Optional[MarketplaceListingUpdatePricingType] = OMIT,
        support_email: typing.Optional[str] = OMIT,
        portal_description: typing.Optional[str] = OMIT,
        teaser_name: typing.Optional[str] = OMIT,
        teaser_short_description: typing.Optional[str] = OMIT,
        teaser_thumbnail: typing.Optional[str] = OMIT,
        details_page_title: typing.Optional[str] = OMIT,
        details_page_description: typing.Optional[str] = OMIT,
        details_page_hero_image: typing.Optional[str] = OMIT,
        details_page_carousel: typing.Optional[typing.Sequence[str]] = OMIT,
        resources_section_description: typing.Optional[str] = OMIT,
        resources_section_benefits_title: typing.Optional[str] = OMIT,
        resources_section_benefits_list: typing.Optional[str] = OMIT,
        resources_section_process_details: typing.Optional[str] = OMIT,
        partner: typing.Optional[str] = OMIT,
        partner_subtext: typing.Optional[str] = OMIT,
        partner_logo: typing.Optional[str] = OMIT,
        partner_website_link: typing.Optional[str] = OMIT,
        last_updated_on: typing.Optional[str] = OMIT,
        requires_customer_portal: typing.Optional[bool] = OMIT,
        process_details_section_title: typing.Optional[str] = OMIT,
        is_new_blueprint: typing.Optional[bool] = OMIT,
        available_in: typing.Optional[str] = OMIT,
        testimonials: typing.Optional[typing.Sequence[str]] = OMIT,
        installation_link: typing.Optional[str] = OMIT,
        installation_slug: typing.Optional[str] = OMIT,
        demo_form_link: typing.Optional[str] = OMIT,
        order: typing.Optional[float] = OMIT,
        categories: typing.Optional[typing.Sequence[str]] = OMIT,
        main_category: typing.Optional[typing.Sequence[str]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> MarketplaceListing:
        """
        Update listing-level fields

        Parameters
        ----------
        listing_id : str

        name : typing.Optional[str]

        slug : typing.Optional[str]

        logo : typing.Optional[str]

        documentation_url : typing.Optional[str]

        pricing_type : typing.Optional[MarketplaceListingUpdatePricingType]

        support_email : typing.Optional[str]

        portal_description : typing.Optional[str]

        teaser_name : typing.Optional[str]

        teaser_short_description : typing.Optional[str]

        teaser_thumbnail : typing.Optional[str]

        details_page_title : typing.Optional[str]

        details_page_description : typing.Optional[str]

        details_page_hero_image : typing.Optional[str]

        details_page_carousel : typing.Optional[typing.Sequence[str]]

        resources_section_description : typing.Optional[str]

        resources_section_benefits_title : typing.Optional[str]

        resources_section_benefits_list : typing.Optional[str]

        resources_section_process_details : typing.Optional[str]

        partner : typing.Optional[str]

        partner_subtext : typing.Optional[str]

        partner_logo : typing.Optional[str]

        partner_website_link : typing.Optional[str]

        last_updated_on : typing.Optional[str]

        requires_customer_portal : typing.Optional[bool]

        process_details_section_title : typing.Optional[str]

        is_new_blueprint : typing.Optional[bool]

        available_in : typing.Optional[str]

        testimonials : typing.Optional[typing.Sequence[str]]

        installation_link : typing.Optional[str]

        installation_slug : typing.Optional[str]

        demo_form_link : typing.Optional[str]

        order : typing.Optional[float]

        categories : typing.Optional[typing.Sequence[str]]

        main_category : typing.Optional[typing.Sequence[str]]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        MarketplaceListing
            Updated marketplace listing

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.marketplace_listings.update_marketplace_listing(
                listing_id="listing_id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.update_marketplace_listing(
            listing_id,
            name=name,
            slug=slug,
            logo=logo,
            documentation_url=documentation_url,
            pricing_type=pricing_type,
            support_email=support_email,
            portal_description=portal_description,
            teaser_name=teaser_name,
            teaser_short_description=teaser_short_description,
            teaser_thumbnail=teaser_thumbnail,
            details_page_title=details_page_title,
            details_page_description=details_page_description,
            details_page_hero_image=details_page_hero_image,
            details_page_carousel=details_page_carousel,
            resources_section_description=resources_section_description,
            resources_section_benefits_title=resources_section_benefits_title,
            resources_section_benefits_list=resources_section_benefits_list,
            resources_section_process_details=resources_section_process_details,
            partner=partner,
            partner_subtext=partner_subtext,
            partner_logo=partner_logo,
            partner_website_link=partner_website_link,
            last_updated_on=last_updated_on,
            requires_customer_portal=requires_customer_portal,
            process_details_section_title=process_details_section_title,
            is_new_blueprint=is_new_blueprint,
            available_in=available_in,
            testimonials=testimonials,
            installation_link=installation_link,
            installation_slug=installation_slug,
            demo_form_link=demo_form_link,
            order=order,
            categories=categories,
            main_category=main_category,
            request_options=request_options,
        )
        return _response.data
