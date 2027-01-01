

import typing
from json.decoder import JSONDecodeError

from ..core.api_error import ApiError
from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.http_response import AsyncHttpResponse, HttpResponse
from ..core.jsonable_encoder import encode_path_param
from ..core.parse_error import ParsingError
from ..core.pydantic_utilities import parse_obj_as
from ..core.request_options import RequestOptions
from ..errors.bad_request_error import BadRequestError
from ..errors.not_found_error import NotFoundError
from ..types.marketplace_listing_version import MarketplaceListingVersion
from .types.list_marketplace_listing_versions_response import ListMarketplaceListingVersionsResponse
from pydantic import ValidationError


OMIT = typing.cast(typing.Any, ...)


class RawMarketplaceListingVersionsClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._client_wrapper = client_wrapper

    def list_marketplace_listing_versions(
        self, listing_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[ListMarketplaceListingVersionsResponse]:
        """
        List all versions for a listing, newest first

        Parameters
        ----------
        listing_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[ListMarketplaceListingVersionsResponse]
            List of versions
        """
        _response = self._client_wrapper.httpx_client.request(
            f"v1/marketplace-listings/{encode_path_param(listing_id)}/versions",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    ListMarketplaceListingVersionsResponse,
                    parse_obj_as(
                        type_=ListMarketplaceListingVersionsResponse,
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

    def create_marketplace_listing_version(
        self, listing_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[MarketplaceListingVersion]:
        """
        Create a draft version; auto-snapshots resources, requiredFeatures, recommendedApps from current blueprint

        Parameters
        ----------
        listing_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[MarketplaceListingVersion]
            Draft version created
        """
        _response = self._client_wrapper.httpx_client.request(
            f"v1/marketplace-listings/{encode_path_param(listing_id)}/versions",
            method="POST",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    MarketplaceListingVersion,
                    parse_obj_as(
                        type_=MarketplaceListingVersion,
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

    def update_marketplace_listing_version(
        self,
        listing_id: str,
        version_id: str,
        *,
        update_note: typing.Optional[str] = OMIT,
        required_features: typing.Optional[typing.Sequence[str]] = OMIT,
        recommended_apps: typing.Optional[typing.Sequence[str]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[MarketplaceListingVersion]:
        """
        Update updateNote, requiredFeatures, or recommendedApps on a draft version

        Parameters
        ----------
        listing_id : str

        version_id : str

        update_note : typing.Optional[str]

        required_features : typing.Optional[typing.Sequence[str]]

        recommended_apps : typing.Optional[typing.Sequence[str]]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[MarketplaceListingVersion]
            Updated version
        """
        _response = self._client_wrapper.httpx_client.request(
            f"v1/marketplace-listings/{encode_path_param(listing_id)}/versions/{encode_path_param(version_id)}",
            method="PATCH",
            json={
                "update_note": update_note,
                "required_features": required_features,
                "recommended_apps": recommended_apps,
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
                    MarketplaceListingVersion,
                    parse_obj_as(
                        type_=MarketplaceListingVersion,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            if _response.status_code == 400:
                raise BadRequestError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Any,
                        parse_obj_as(
                            type_=typing.Any,
                            object_=_response.json(),
                        ),
                    ),
                )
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

    def publish_marketplace_listing_version(
        self,
        listing_id: str,
        version_id: str,
        *,
        version_name: str,
        update_note: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[MarketplaceListingVersion]:
        """
        Publish a draft version; archives the previous live version

        Parameters
        ----------
        listing_id : str

        version_id : str

        version_name : str

        update_note : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[MarketplaceListingVersion]
            Published version
        """
        _response = self._client_wrapper.httpx_client.request(
            f"v1/marketplace-listings/{encode_path_param(listing_id)}/versions/{encode_path_param(version_id)}/publish",
            method="POST",
            json={
                "version_name": version_name,
                "update_note": update_note,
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
                    MarketplaceListingVersion,
                    parse_obj_as(
                        type_=MarketplaceListingVersion,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            if _response.status_code == 400:
                raise BadRequestError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Any,
                        parse_obj_as(
                            type_=typing.Any,
                            object_=_response.json(),
                        ),
                    ),
                )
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


class AsyncRawMarketplaceListingVersionsClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._client_wrapper = client_wrapper

    async def list_marketplace_listing_versions(
        self, listing_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[ListMarketplaceListingVersionsResponse]:
        """
        List all versions for a listing, newest first

        Parameters
        ----------
        listing_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[ListMarketplaceListingVersionsResponse]
            List of versions
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"v1/marketplace-listings/{encode_path_param(listing_id)}/versions",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    ListMarketplaceListingVersionsResponse,
                    parse_obj_as(
                        type_=ListMarketplaceListingVersionsResponse,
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

    async def create_marketplace_listing_version(
        self, listing_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[MarketplaceListingVersion]:
        """
        Create a draft version; auto-snapshots resources, requiredFeatures, recommendedApps from current blueprint

        Parameters
        ----------
        listing_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[MarketplaceListingVersion]
            Draft version created
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"v1/marketplace-listings/{encode_path_param(listing_id)}/versions",
            method="POST",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    MarketplaceListingVersion,
                    parse_obj_as(
                        type_=MarketplaceListingVersion,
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

    async def update_marketplace_listing_version(
        self,
        listing_id: str,
        version_id: str,
        *,
        update_note: typing.Optional[str] = OMIT,
        required_features: typing.Optional[typing.Sequence[str]] = OMIT,
        recommended_apps: typing.Optional[typing.Sequence[str]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[MarketplaceListingVersion]:
        """
        Update updateNote, requiredFeatures, or recommendedApps on a draft version

        Parameters
        ----------
        listing_id : str

        version_id : str

        update_note : typing.Optional[str]

        required_features : typing.Optional[typing.Sequence[str]]

        recommended_apps : typing.Optional[typing.Sequence[str]]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[MarketplaceListingVersion]
            Updated version
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"v1/marketplace-listings/{encode_path_param(listing_id)}/versions/{encode_path_param(version_id)}",
            method="PATCH",
            json={
                "update_note": update_note,
                "required_features": required_features,
                "recommended_apps": recommended_apps,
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
                    MarketplaceListingVersion,
                    parse_obj_as(
                        type_=MarketplaceListingVersion,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            if _response.status_code == 400:
                raise BadRequestError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Any,
                        parse_obj_as(
                            type_=typing.Any,
                            object_=_response.json(),
                        ),
                    ),
                )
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

    async def publish_marketplace_listing_version(
        self,
        listing_id: str,
        version_id: str,
        *,
        version_name: str,
        update_note: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[MarketplaceListingVersion]:
        """
        Publish a draft version; archives the previous live version

        Parameters
        ----------
        listing_id : str

        version_id : str

        version_name : str

        update_note : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[MarketplaceListingVersion]
            Published version
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"v1/marketplace-listings/{encode_path_param(listing_id)}/versions/{encode_path_param(version_id)}/publish",
            method="POST",
            json={
                "version_name": version_name,
                "update_note": update_note,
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
                    MarketplaceListingVersion,
                    parse_obj_as(
                        type_=MarketplaceListingVersion,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            if _response.status_code == 400:
                raise BadRequestError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Any,
                        parse_obj_as(
                            type_=typing.Any,
                            object_=_response.json(),
                        ),
                    ),
                )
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
