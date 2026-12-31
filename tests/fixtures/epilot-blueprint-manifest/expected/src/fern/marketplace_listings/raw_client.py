

import typing
from json.decoder import JSONDecodeError

from ..core.api_error import ApiError
from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.http_response import AsyncHttpResponse, HttpResponse
from ..core.jsonable_encoder import encode_path_param
from ..core.parse_error import ParsingError
from ..core.pydantic_utilities import parse_obj_as
from ..core.request_options import RequestOptions
from ..errors.conflict_error import ConflictError
from ..errors.not_found_error import NotFoundError
from ..types.marketplace_listing import MarketplaceListing
from .types.get_marketplace_listing_by_id_response import GetMarketplaceListingByIdResponse
from .types.get_marketplace_listing_response import GetMarketplaceListingResponse
from .types.list_marketplace_listings_response import ListMarketplaceListingsResponse
from .types.marketplace_listing_update_pricing_type import MarketplaceListingUpdatePricingType
from pydantic import ValidationError


OMIT = typing.cast(typing.Any, ...)


class RawMarketplaceListingsClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._client_wrapper = client_wrapper

    def get_marketplace_listing(
        self, blueprint_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[GetMarketplaceListingResponse]:
        """
        Get marketplace listing for a blueprint including all versions

        Parameters
        ----------
        blueprint_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[GetMarketplaceListingResponse]
            Marketplace listing with versions
        """
        _response = self._client_wrapper.httpx_client.request(
            f"v1/blueprints/{encode_path_param(blueprint_id)}/marketplace-listing",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    GetMarketplaceListingResponse,
                    parse_obj_as(
                        type_=GetMarketplaceListingResponse,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            if _response.status_code == 404:
                raise NotFoundError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Any,
                        parse_obj_as(
                            type_=typing.Any,
                            object_=_response.json(),
                        ),
                    ),
                )
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    def create_marketplace_listing(
        self,
        blueprint_id: str,
        *,
        name: str,
        slug: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[MarketplaceListing]:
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
        HttpResponse[MarketplaceListing]
            Marketplace listing created
        """
        _response = self._client_wrapper.httpx_client.request(
            f"v1/blueprints/{encode_path_param(blueprint_id)}/marketplace-listing",
            method="POST",
            json={
                "name": name,
                "slug": slug,
            },
            headers={
                "content-type": "application/json",
            },
            request_options=request_options,
            omit=OMIT,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    MarketplaceListing,
                    parse_obj_as(
                        type_=MarketplaceListing,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            if _response.status_code == 409:
                raise ConflictError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Any,
                        parse_obj_as(
                            type_=typing.Any,
                            object_=_response.json(),
                        ),
                    ),
                )
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    def list_marketplace_listings(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[ListMarketplaceListingsResponse]:
        """
        List all marketplace listings for the authenticated organization

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[ListMarketplaceListingsResponse]
            List of marketplace listings
        """
        _response = self._client_wrapper.httpx_client.request(
            "v1/marketplace-listings",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    ListMarketplaceListingsResponse,
                    parse_obj_as(
                        type_=ListMarketplaceListingsResponse,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    def get_marketplace_listing_by_id(
        self, listing_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[GetMarketplaceListingByIdResponse]:
        """
        Get marketplace listing by listing ID including all versions

        Parameters
        ----------
        listing_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[GetMarketplaceListingByIdResponse]
            Marketplace listing with versions
        """
        _response = self._client_wrapper.httpx_client.request(
            f"v1/marketplace-listings/{encode_path_param(listing_id)}",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    GetMarketplaceListingByIdResponse,
                    parse_obj_as(
                        type_=GetMarketplaceListingByIdResponse,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            if _response.status_code == 404:
                raise NotFoundError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Any,
                        parse_obj_as(
                            type_=typing.Any,
                            object_=_response.json(),
                        ),
                    ),
                )
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    def delete_marketplace_listing(
        self, listing_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[None]:
        """
        Delete listing and all versions

        Parameters
        ----------
        listing_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[None]
        """
        _response = self._client_wrapper.httpx_client.request(
            f"v1/marketplace-listings/{encode_path_param(listing_id)}",
            method="DELETE",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                return HttpResponse(response=_response, data=None)
            if _response.status_code == 404:
                raise NotFoundError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Any,
                        parse_obj_as(
                            type_=typing.Any,
                            object_=_response.json(),
                        ),
                    ),
                )
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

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
    ) -> HttpResponse[MarketplaceListing]:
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
        HttpResponse[MarketplaceListing]
            Updated marketplace listing
        """
        _response = self._client_wrapper.httpx_client.request(
            f"v1/marketplace-listings/{encode_path_param(listing_id)}",
            method="PATCH",
            json={
                "name": name,
                "slug": slug,
                "logo": logo,
                "documentation_url": documentation_url,
                "pricing_type": pricing_type,
                "support_email": support_email,
                "portal_description": portal_description,
                "teaser_name": teaser_name,
                "teaser_short_description": teaser_short_description,
                "teaser_thumbnail": teaser_thumbnail,
                "details_page_title": details_page_title,
                "details_page_description": details_page_description,
                "details_page_hero_image": details_page_hero_image,
                "details_page_carousel": details_page_carousel,
                "resources_section_description": resources_section_description,
                "resources_section_benefits_title": resources_section_benefits_title,
                "resources_section_benefits_list": resources_section_benefits_list,
                "resources_section_process_details": resources_section_process_details,
                "partner": partner,
                "partner_subtext": partner_subtext,
                "partner_logo": partner_logo,
                "partner_website_link": partner_website_link,
                "last_updated_on": last_updated_on,
                "requires_customer_portal": requires_customer_portal,
                "process_details_section_title": process_details_section_title,
                "is_new_blueprint": is_new_blueprint,
                "available_in": available_in,
                "testimonials": testimonials,
                "installation_link": installation_link,
                "installation_slug": installation_slug,
                "demo_form_link": demo_form_link,
                "order": order,
                "categories": categories,
                "main_category": main_category,
            },
            headers={
                "content-type": "application/json",
            },
            request_options=request_options,
            omit=OMIT,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    MarketplaceListing,
                    parse_obj_as(
                        type_=MarketplaceListing,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            if _response.status_code == 404:
                raise NotFoundError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Any,
                        parse_obj_as(
                            type_=typing.Any,
                            object_=_response.json(),
                        ),
                    ),
                )
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)


class AsyncRawMarketplaceListingsClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._client_wrapper = client_wrapper

    async def get_marketplace_listing(
        self, blueprint_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[GetMarketplaceListingResponse]:
        """
        Get marketplace listing for a blueprint including all versions

        Parameters
        ----------
        blueprint_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[GetMarketplaceListingResponse]
            Marketplace listing with versions
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"v1/blueprints/{encode_path_param(blueprint_id)}/marketplace-listing",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    GetMarketplaceListingResponse,
                    parse_obj_as(
                        type_=GetMarketplaceListingResponse,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            if _response.status_code == 404:
                raise NotFoundError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Any,
                        parse_obj_as(
                            type_=typing.Any,
                            object_=_response.json(),
                        ),
                    ),
                )
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    async def create_marketplace_listing(
        self,
        blueprint_id: str,
        *,
        name: str,
        slug: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[MarketplaceListing]:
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
        AsyncHttpResponse[MarketplaceListing]
            Marketplace listing created
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"v1/blueprints/{encode_path_param(blueprint_id)}/marketplace-listing",
            method="POST",
            json={
                "name": name,
                "slug": slug,
            },
            headers={
                "content-type": "application/json",
            },
            request_options=request_options,
            omit=OMIT,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    MarketplaceListing,
                    parse_obj_as(
                        type_=MarketplaceListing,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            if _response.status_code == 409:
                raise ConflictError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Any,
                        parse_obj_as(
                            type_=typing.Any,
                            object_=_response.json(),
                        ),
                    ),
                )
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    async def list_marketplace_listings(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[ListMarketplaceListingsResponse]:
        """
        List all marketplace listings for the authenticated organization

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[ListMarketplaceListingsResponse]
            List of marketplace listings
        """
        _response = await self._client_wrapper.httpx_client.request(
            "v1/marketplace-listings",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    ListMarketplaceListingsResponse,
                    parse_obj_as(
                        type_=ListMarketplaceListingsResponse,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    async def get_marketplace_listing_by_id(
        self, listing_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[GetMarketplaceListingByIdResponse]:
        """
        Get marketplace listing by listing ID including all versions

        Parameters
        ----------
        listing_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[GetMarketplaceListingByIdResponse]
            Marketplace listing with versions
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"v1/marketplace-listings/{encode_path_param(listing_id)}",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    GetMarketplaceListingByIdResponse,
                    parse_obj_as(
                        type_=GetMarketplaceListingByIdResponse,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            if _response.status_code == 404:
                raise NotFoundError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Any,
                        parse_obj_as(
                            type_=typing.Any,
                            object_=_response.json(),
                        ),
                    ),
                )
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    async def delete_marketplace_listing(
        self, listing_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[None]:
        """
        Delete listing and all versions

        Parameters
        ----------
        listing_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[None]
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"v1/marketplace-listings/{encode_path_param(listing_id)}",
            method="DELETE",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                return AsyncHttpResponse(response=_response, data=None)
            if _response.status_code == 404:
                raise NotFoundError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Any,
                        parse_obj_as(
                            type_=typing.Any,
                            object_=_response.json(),
                        ),
                    ),
                )
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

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
    ) -> AsyncHttpResponse[MarketplaceListing]:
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
        AsyncHttpResponse[MarketplaceListing]
            Updated marketplace listing
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"v1/marketplace-listings/{encode_path_param(listing_id)}",
            method="PATCH",
            json={
                "name": name,
                "slug": slug,
                "logo": logo,
                "documentation_url": documentation_url,
                "pricing_type": pricing_type,
                "support_email": support_email,
                "portal_description": portal_description,
                "teaser_name": teaser_name,
                "teaser_short_description": teaser_short_description,
                "teaser_thumbnail": teaser_thumbnail,
                "details_page_title": details_page_title,
                "details_page_description": details_page_description,
                "details_page_hero_image": details_page_hero_image,
                "details_page_carousel": details_page_carousel,
                "resources_section_description": resources_section_description,
                "resources_section_benefits_title": resources_section_benefits_title,
                "resources_section_benefits_list": resources_section_benefits_list,
                "resources_section_process_details": resources_section_process_details,
                "partner": partner,
                "partner_subtext": partner_subtext,
                "partner_logo": partner_logo,
                "partner_website_link": partner_website_link,
                "last_updated_on": last_updated_on,
                "requires_customer_portal": requires_customer_portal,
                "process_details_section_title": process_details_section_title,
                "is_new_blueprint": is_new_blueprint,
                "available_in": available_in,
                "testimonials": testimonials,
                "installation_link": installation_link,
                "installation_slug": installation_slug,
                "demo_form_link": demo_form_link,
                "order": order,
                "categories": categories,
                "main_category": main_category,
            },
            headers={
                "content-type": "application/json",
            },
            request_options=request_options,
            omit=OMIT,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    MarketplaceListing,
                    parse_obj_as(
                        type_=MarketplaceListing,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            if _response.status_code == 404:
                raise NotFoundError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Any,
                        parse_obj_as(
                            type_=typing.Any,
                            object_=_response.json(),
                        ),
                    ),
                )
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)
