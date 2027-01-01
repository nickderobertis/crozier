

import typing
from json.decoder import JSONDecodeError

from ..core.api_error import ApiError
from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.http_response import AsyncHttpResponse, HttpResponse
from ..core.jsonable_encoder import encode_path_param
from ..core.parse_error import ParsingError
from ..core.pydantic_utilities import parse_obj_as
from ..core.request_options import RequestOptions
from ..types.token_response import TokenResponse
from .types.get_nf_ts_request_order import GetNfTsRequestOrder
from .types.get_nf_ts_request_sort_item import GetNfTsRequestSortItem
from .types.get_nf_ts_response import GetNfTsResponse
from .types.get_owned_nf_ts_request_blockchain_descriptor import GetOwnedNfTsRequestBlockchainDescriptor
from .types.get_owned_nf_ts_request_order import GetOwnedNfTsRequestOrder
from .types.get_owned_nf_ts_request_sort_item import GetOwnedNfTsRequestSortItem
from .types.get_owned_nf_ts_request_status import GetOwnedNfTsRequestStatus
from .types.get_owned_nf_ts_response import GetOwnedNfTsResponse
from .types.list_owned_collections_request_order import ListOwnedCollectionsRequestOrder
from .types.list_owned_collections_request_sort_item import ListOwnedCollectionsRequestSortItem
from .types.list_owned_collections_response import ListOwnedCollectionsResponse
from .types.refresh_nft_ownership_by_vault_request_blockchain_descriptor import (
    RefreshNftOwnershipByVaultRequestBlockchainDescriptor,
)
from .types.update_token_ownership_status_dto_status import UpdateTokenOwnershipStatusDtoStatus
from pydantic import ValidationError


OMIT = typing.cast(typing.Any, ...)


class RawNfTsBetaClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._client_wrapper = client_wrapper

    def get_owned_nf_ts(
        self,
        *,
        blockchain_descriptor: typing.Optional[GetOwnedNfTsRequestBlockchainDescriptor] = None,
        vault_account_ids: typing.Optional[str] = None,
        ids: typing.Optional[str] = None,
        collection_ids: typing.Optional[str] = None,
        page_cursor: typing.Optional[str] = None,
        page_size: typing.Optional[float] = None,
        sort: typing.Optional[
            typing.Union[GetOwnedNfTsRequestSortItem, typing.Sequence[GetOwnedNfTsRequestSortItem]]
        ] = None,
        order: typing.Optional[GetOwnedNfTsRequestOrder] = None,
        status: typing.Optional[GetOwnedNfTsRequestStatus] = None,
        search: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[GetOwnedNfTsResponse]:
        """
        Returns all tokens and their data in your workspace.

        **Note**: This endpoint is now in Beta, disabled for general availability at this time.

        To enroll in beta & enable this endpoint, contact your Fireblocks Customer Success Manager or reach out to [CSM@fireblocks.com](mailto:CSM@fireblocks.com).

        Parameters
        ----------
        blockchain_descriptor : typing.Optional[GetOwnedNfTsRequestBlockchainDescriptor]
            Blockchain descriptor filter

        vault_account_ids : typing.Optional[str]
            A comma separated list of Vault Account IDs. Up to 100 are allowed in a single request

        ids : typing.Optional[str]
            A comma separated list of NFT IDs. Up to 100 are allowed in a single request.

        collection_ids : typing.Optional[str]
            A comma separated list of collection IDs. Up to 100 are allowed in a single request.

        page_cursor : typing.Optional[str]
            Page cursor to fetch

        page_size : typing.Optional[float]
            Items per page (max 100)

        sort : typing.Optional[typing.Union[GetOwnedNfTsRequestSortItem, typing.Sequence[GetOwnedNfTsRequestSortItem]]]
            Sort by param, it can be one param or a list of params separated by comma

        order : typing.Optional[GetOwnedNfTsRequestOrder]
            Order direction, it can be `ASC` for ascending or `DESC` for descending

        status : typing.Optional[GetOwnedNfTsRequestStatus]
            Token ownership status

        search : typing.Optional[str]
            Search owned tokens and their collections. Possible criteria for search:  token name and id within the contract/collection, collection name, blockchain descriptor and name.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[GetOwnedNfTsResponse]

        """
        _response = self._client_wrapper.httpx_client.request(
            "nfts/ownership/tokens",
            method="GET",
            params={
                "blockchainDescriptor": blockchain_descriptor,
                "vaultAccountIds": vault_account_ids,
                "ids": ids,
                "collectionIds": collection_ids,
                "pageCursor": page_cursor,
                "pageSize": page_size,
                "sort": sort,
                "order": order,
                "status": status,
                "search": search,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    GetOwnedNfTsResponse,
                    parse_obj_as(
                        type_=GetOwnedNfTsResponse,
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

    def refresh_nft_ownership_by_vault(
        self,
        *,
        blockchain_descriptor: RefreshNftOwnershipByVaultRequestBlockchainDescriptor,
        vault_account_id: str,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[None]:
        """
        Updates all tokens and balances per blockchain and vault account.

        **Note**: This endpoint is now in Beta, disabled for general availability at this time.

        To enroll in beta & enable this endpoint, contact your Fireblocks Customer Success Manager or reach out to [CSM@fireblocks.com](mailto:CSM@fireblocks.com).

        Parameters
        ----------
        blockchain_descriptor : RefreshNftOwnershipByVaultRequestBlockchainDescriptor
            Blockchain descriptor filter

        vault_account_id : str
            Vault account filter

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[None]
        """
        _response = self._client_wrapper.httpx_client.request(
            "nfts/ownership/tokens",
            method="PUT",
            params={
                "blockchainDescriptor": blockchain_descriptor,
                "vaultAccountId": vault_account_id,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                return HttpResponse(response=_response, data=None)
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    def list_owned_collections(
        self,
        *,
        search: typing.Optional[str] = None,
        page_cursor: typing.Optional[str] = None,
        page_size: typing.Optional[float] = None,
        sort: typing.Optional[
            typing.Union[ListOwnedCollectionsRequestSortItem, typing.Sequence[ListOwnedCollectionsRequestSortItem]]
        ] = None,
        order: typing.Optional[ListOwnedCollectionsRequestOrder] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[ListOwnedCollectionsResponse]:
        """
        Returns all collections in your workspace

        **Note**: This endpoint is now in Beta, disabled for general availability at this time.

        To enroll in beta & enable this endpoint, contact your Fireblocks Customer Success Manager or reach out to [CSM@fireblocks.com](mailto:CSM@fireblocks.com).

        Parameters
        ----------
        search : typing.Optional[str]
            Search owned collections. Possible criteria for search: collection name, collection contract address.

        page_cursor : typing.Optional[str]
            Page cursor to fetch

        page_size : typing.Optional[float]
            Items per page (max 100)

        sort : typing.Optional[typing.Union[ListOwnedCollectionsRequestSortItem, typing.Sequence[ListOwnedCollectionsRequestSortItem]]]
            Sort by param, it can be one param or a list of params separated by comma

        order : typing.Optional[ListOwnedCollectionsRequestOrder]
            Order direction, it can be `ASC` for ascending or `DESC` for descending

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[ListOwnedCollectionsResponse]

        """
        _response = self._client_wrapper.httpx_client.request(
            "nfts/ownership/collections",
            method="GET",
            params={
                "search": search,
                "pageCursor": page_cursor,
                "pageSize": page_size,
                "sort": sort,
                "order": order,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    ListOwnedCollectionsResponse,
                    parse_obj_as(
                        type_=ListOwnedCollectionsResponse,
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

    def get_nft(
        self, id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[TokenResponse]:
        """
        Returns the requested token data.

        **Note**: This endpoint is now in Beta, disabled for general availability at this time.

        To enroll in beta & enable this endpoint, contact your Fireblocks Customer Success Manager or reach out to [CSM@fireblocks.com](mailto:CSM@fireblocks.com).

        Parameters
        ----------
        id : str
            NFT ID

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[TokenResponse]

        """
        _response = self._client_wrapper.httpx_client.request(
            f"nfts/tokens/{encode_path_param(id)}",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    TokenResponse,
                    parse_obj_as(
                        type_=TokenResponse,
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

    def refresh_nft_metadata(
        self, id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[None]:
        """
        Updates the latest token metadata.

        **Note**: This endpoint is now in Beta, disabled for general availability at this time.

        To enroll in beta & enable this endpoint, contact your Fireblocks Customer Success Manager or reach out to [CSM@fireblocks.com](mailto:CSM@fireblocks.com).

        Parameters
        ----------
        id : str
            NFT ID

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[None]
        """
        _response = self._client_wrapper.httpx_client.request(
            f"nfts/tokens/{encode_path_param(id)}",
            method="PUT",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                return HttpResponse(response=_response, data=None)
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    def get_nf_ts(
        self,
        *,
        ids: str,
        page_cursor: typing.Optional[str] = None,
        page_size: typing.Optional[float] = None,
        sort: typing.Optional[typing.Union[GetNfTsRequestSortItem, typing.Sequence[GetNfTsRequestSortItem]]] = None,
        order: typing.Optional[GetNfTsRequestOrder] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[GetNfTsResponse]:
        """
        Returns the requested tokens data

        **Note**: This endpoint is now in Beta, disabled for general availability at this time.

        To enroll in beta & enable this endpoint, contact your Fireblocks Customer Success Manager or reach out to [CSM@fireblocks.com](mailto:CSM@fireblocks.com).

        Parameters
        ----------
        ids : str
            A comma separated list of NFT IDs. Up to 100 are allowed in a single request.

        page_cursor : typing.Optional[str]
            Page cursor to fetch

        page_size : typing.Optional[float]
            Items per page (max 100)

        sort : typing.Optional[typing.Union[GetNfTsRequestSortItem, typing.Sequence[GetNfTsRequestSortItem]]]
            Sort by param, it can be one param or a list of params separated by comma

        order : typing.Optional[GetNfTsRequestOrder]
            Order direction, it can be `ASC` for ascending or `DESC` for descending

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[GetNfTsResponse]

        """
        _response = self._client_wrapper.httpx_client.request(
            "nfts/tokens",
            method="GET",
            params={
                "ids": ids,
                "pageCursor": page_cursor,
                "pageSize": page_size,
                "sort": sort,
                "order": order,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    GetNfTsResponse,
                    parse_obj_as(
                        type_=GetNfTsResponse,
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

    def update_token_ownership_status(
        self,
        id: str,
        *,
        status: UpdateTokenOwnershipStatusDtoStatus,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[None]:
        """
        Updates token ownership status for a tenant, in all tenant vaults.

        **Note**: This endpoint is now in Beta, disabled for general availability at this time.

        To enroll in beta & enable this endpoint, contact your Fireblocks Customer Success Manager or reach out to [CSM@fireblocks.com](mailto:CSM@fireblocks.com).

        Parameters
        ----------
        id : str
            NFT ID

        status : UpdateTokenOwnershipStatusDtoStatus

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[None]
        """
        _response = self._client_wrapper.httpx_client.request(
            f"nfts/ownership/tokens/{encode_path_param(id)}/status",
            method="PUT",
            json={
                "status": status,
            },
            headers={
                "content-type": "application/json",
            },
            request_options=request_options,
            omit=OMIT,
        )
        try:
            if 200 <= _response.status_code < 300:
                return HttpResponse(response=_response, data=None)
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)


class AsyncRawNfTsBetaClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._client_wrapper = client_wrapper

    async def get_owned_nf_ts(
        self,
        *,
        blockchain_descriptor: typing.Optional[GetOwnedNfTsRequestBlockchainDescriptor] = None,
        vault_account_ids: typing.Optional[str] = None,
        ids: typing.Optional[str] = None,
        collection_ids: typing.Optional[str] = None,
        page_cursor: typing.Optional[str] = None,
        page_size: typing.Optional[float] = None,
        sort: typing.Optional[
            typing.Union[GetOwnedNfTsRequestSortItem, typing.Sequence[GetOwnedNfTsRequestSortItem]]
        ] = None,
        order: typing.Optional[GetOwnedNfTsRequestOrder] = None,
        status: typing.Optional[GetOwnedNfTsRequestStatus] = None,
        search: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[GetOwnedNfTsResponse]:
        """
        Returns all tokens and their data in your workspace.

        **Note**: This endpoint is now in Beta, disabled for general availability at this time.

        To enroll in beta & enable this endpoint, contact your Fireblocks Customer Success Manager or reach out to [CSM@fireblocks.com](mailto:CSM@fireblocks.com).

        Parameters
        ----------
        blockchain_descriptor : typing.Optional[GetOwnedNfTsRequestBlockchainDescriptor]
            Blockchain descriptor filter

        vault_account_ids : typing.Optional[str]
            A comma separated list of Vault Account IDs. Up to 100 are allowed in a single request

        ids : typing.Optional[str]
            A comma separated list of NFT IDs. Up to 100 are allowed in a single request.

        collection_ids : typing.Optional[str]
            A comma separated list of collection IDs. Up to 100 are allowed in a single request.

        page_cursor : typing.Optional[str]
            Page cursor to fetch

        page_size : typing.Optional[float]
            Items per page (max 100)

        sort : typing.Optional[typing.Union[GetOwnedNfTsRequestSortItem, typing.Sequence[GetOwnedNfTsRequestSortItem]]]
            Sort by param, it can be one param or a list of params separated by comma

        order : typing.Optional[GetOwnedNfTsRequestOrder]
            Order direction, it can be `ASC` for ascending or `DESC` for descending

        status : typing.Optional[GetOwnedNfTsRequestStatus]
            Token ownership status

        search : typing.Optional[str]
            Search owned tokens and their collections. Possible criteria for search:  token name and id within the contract/collection, collection name, blockchain descriptor and name.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[GetOwnedNfTsResponse]

        """
        _response = await self._client_wrapper.httpx_client.request(
            "nfts/ownership/tokens",
            method="GET",
            params={
                "blockchainDescriptor": blockchain_descriptor,
                "vaultAccountIds": vault_account_ids,
                "ids": ids,
                "collectionIds": collection_ids,
                "pageCursor": page_cursor,
                "pageSize": page_size,
                "sort": sort,
                "order": order,
                "status": status,
                "search": search,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    GetOwnedNfTsResponse,
                    parse_obj_as(
                        type_=GetOwnedNfTsResponse,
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

    async def refresh_nft_ownership_by_vault(
        self,
        *,
        blockchain_descriptor: RefreshNftOwnershipByVaultRequestBlockchainDescriptor,
        vault_account_id: str,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[None]:
        """
        Updates all tokens and balances per blockchain and vault account.

        **Note**: This endpoint is now in Beta, disabled for general availability at this time.

        To enroll in beta & enable this endpoint, contact your Fireblocks Customer Success Manager or reach out to [CSM@fireblocks.com](mailto:CSM@fireblocks.com).

        Parameters
        ----------
        blockchain_descriptor : RefreshNftOwnershipByVaultRequestBlockchainDescriptor
            Blockchain descriptor filter

        vault_account_id : str
            Vault account filter

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[None]
        """
        _response = await self._client_wrapper.httpx_client.request(
            "nfts/ownership/tokens",
            method="PUT",
            params={
                "blockchainDescriptor": blockchain_descriptor,
                "vaultAccountId": vault_account_id,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                return AsyncHttpResponse(response=_response, data=None)
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    async def list_owned_collections(
        self,
        *,
        search: typing.Optional[str] = None,
        page_cursor: typing.Optional[str] = None,
        page_size: typing.Optional[float] = None,
        sort: typing.Optional[
            typing.Union[ListOwnedCollectionsRequestSortItem, typing.Sequence[ListOwnedCollectionsRequestSortItem]]
        ] = None,
        order: typing.Optional[ListOwnedCollectionsRequestOrder] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[ListOwnedCollectionsResponse]:
        """
        Returns all collections in your workspace

        **Note**: This endpoint is now in Beta, disabled for general availability at this time.

        To enroll in beta & enable this endpoint, contact your Fireblocks Customer Success Manager or reach out to [CSM@fireblocks.com](mailto:CSM@fireblocks.com).

        Parameters
        ----------
        search : typing.Optional[str]
            Search owned collections. Possible criteria for search: collection name, collection contract address.

        page_cursor : typing.Optional[str]
            Page cursor to fetch

        page_size : typing.Optional[float]
            Items per page (max 100)

        sort : typing.Optional[typing.Union[ListOwnedCollectionsRequestSortItem, typing.Sequence[ListOwnedCollectionsRequestSortItem]]]
            Sort by param, it can be one param or a list of params separated by comma

        order : typing.Optional[ListOwnedCollectionsRequestOrder]
            Order direction, it can be `ASC` for ascending or `DESC` for descending

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[ListOwnedCollectionsResponse]

        """
        _response = await self._client_wrapper.httpx_client.request(
            "nfts/ownership/collections",
            method="GET",
            params={
                "search": search,
                "pageCursor": page_cursor,
                "pageSize": page_size,
                "sort": sort,
                "order": order,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    ListOwnedCollectionsResponse,
                    parse_obj_as(
                        type_=ListOwnedCollectionsResponse,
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

    async def get_nft(
        self, id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[TokenResponse]:
        """
        Returns the requested token data.

        **Note**: This endpoint is now in Beta, disabled for general availability at this time.

        To enroll in beta & enable this endpoint, contact your Fireblocks Customer Success Manager or reach out to [CSM@fireblocks.com](mailto:CSM@fireblocks.com).

        Parameters
        ----------
        id : str
            NFT ID

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[TokenResponse]

        """
        _response = await self._client_wrapper.httpx_client.request(
            f"nfts/tokens/{encode_path_param(id)}",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    TokenResponse,
                    parse_obj_as(
                        type_=TokenResponse,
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

    async def refresh_nft_metadata(
        self, id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[None]:
        """
        Updates the latest token metadata.

        **Note**: This endpoint is now in Beta, disabled for general availability at this time.

        To enroll in beta & enable this endpoint, contact your Fireblocks Customer Success Manager or reach out to [CSM@fireblocks.com](mailto:CSM@fireblocks.com).

        Parameters
        ----------
        id : str
            NFT ID

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[None]
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"nfts/tokens/{encode_path_param(id)}",
            method="PUT",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                return AsyncHttpResponse(response=_response, data=None)
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    async def get_nf_ts(
        self,
        *,
        ids: str,
        page_cursor: typing.Optional[str] = None,
        page_size: typing.Optional[float] = None,
        sort: typing.Optional[typing.Union[GetNfTsRequestSortItem, typing.Sequence[GetNfTsRequestSortItem]]] = None,
        order: typing.Optional[GetNfTsRequestOrder] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[GetNfTsResponse]:
        """
        Returns the requested tokens data

        **Note**: This endpoint is now in Beta, disabled for general availability at this time.

        To enroll in beta & enable this endpoint, contact your Fireblocks Customer Success Manager or reach out to [CSM@fireblocks.com](mailto:CSM@fireblocks.com).

        Parameters
        ----------
        ids : str
            A comma separated list of NFT IDs. Up to 100 are allowed in a single request.

        page_cursor : typing.Optional[str]
            Page cursor to fetch

        page_size : typing.Optional[float]
            Items per page (max 100)

        sort : typing.Optional[typing.Union[GetNfTsRequestSortItem, typing.Sequence[GetNfTsRequestSortItem]]]
            Sort by param, it can be one param or a list of params separated by comma

        order : typing.Optional[GetNfTsRequestOrder]
            Order direction, it can be `ASC` for ascending or `DESC` for descending

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[GetNfTsResponse]

        """
        _response = await self._client_wrapper.httpx_client.request(
            "nfts/tokens",
            method="GET",
            params={
                "ids": ids,
                "pageCursor": page_cursor,
                "pageSize": page_size,
                "sort": sort,
                "order": order,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    GetNfTsResponse,
                    parse_obj_as(
                        type_=GetNfTsResponse,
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

    async def update_token_ownership_status(
        self,
        id: str,
        *,
        status: UpdateTokenOwnershipStatusDtoStatus,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[None]:
        """
        Updates token ownership status for a tenant, in all tenant vaults.

        **Note**: This endpoint is now in Beta, disabled for general availability at this time.

        To enroll in beta & enable this endpoint, contact your Fireblocks Customer Success Manager or reach out to [CSM@fireblocks.com](mailto:CSM@fireblocks.com).

        Parameters
        ----------
        id : str
            NFT ID

        status : UpdateTokenOwnershipStatusDtoStatus

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[None]
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"nfts/ownership/tokens/{encode_path_param(id)}/status",
            method="PUT",
            json={
                "status": status,
            },
            headers={
                "content-type": "application/json",
            },
            request_options=request_options,
            omit=OMIT,
        )
        try:
            if 200 <= _response.status_code < 300:
                return AsyncHttpResponse(response=_response, data=None)
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)
