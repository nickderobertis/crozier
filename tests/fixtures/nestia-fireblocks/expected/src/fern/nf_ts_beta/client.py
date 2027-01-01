

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.token_response import TokenResponse
from .raw_client import AsyncRawNfTsBetaClient, RawNfTsBetaClient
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


OMIT = typing.cast(typing.Any, ...)


class NfTsBetaClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawNfTsBetaClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawNfTsBetaClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawNfTsBetaClient
        """
        return self._raw_client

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
    ) -> GetOwnedNfTsResponse:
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
        GetOwnedNfTsResponse


        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )
        client.nf_ts_beta.get_owned_nf_ts()
        """
        _response = self._raw_client.get_owned_nf_ts(
            blockchain_descriptor=blockchain_descriptor,
            vault_account_ids=vault_account_ids,
            ids=ids,
            collection_ids=collection_ids,
            page_cursor=page_cursor,
            page_size=page_size,
            sort=sort,
            order=order,
            status=status,
            search=search,
            request_options=request_options,
        )
        return _response.data

    def refresh_nft_ownership_by_vault(
        self,
        *,
        blockchain_descriptor: RefreshNftOwnershipByVaultRequestBlockchainDescriptor,
        vault_account_id: str,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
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
        None

        Examples
        --------
        from fern.nf_ts_beta import (
            RefreshNftOwnershipByVaultRequestBlockchainDescriptor,
        )

        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )
        client.nf_ts_beta.refresh_nft_ownership_by_vault(
            blockchain_descriptor=RefreshNftOwnershipByVaultRequestBlockchainDescriptor.ETH,
            vault_account_id="vaultAccountId",
        )
        """
        _response = self._raw_client.refresh_nft_ownership_by_vault(
            blockchain_descriptor=blockchain_descriptor,
            vault_account_id=vault_account_id,
            request_options=request_options,
        )
        return _response.data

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
    ) -> ListOwnedCollectionsResponse:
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
        ListOwnedCollectionsResponse


        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )
        client.nf_ts_beta.list_owned_collections()
        """
        _response = self._raw_client.list_owned_collections(
            search=search,
            page_cursor=page_cursor,
            page_size=page_size,
            sort=sort,
            order=order,
            request_options=request_options,
        )
        return _response.data

    def get_nft(self, id: str, *, request_options: typing.Optional[RequestOptions] = None) -> TokenResponse:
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
        TokenResponse


        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )
        client.nf_ts_beta.get_nft(
            id="NFT-abcdefabcdefabcdefabcdefabcdefabcdefabcd",
        )
        """
        _response = self._raw_client.get_nft(id, request_options=request_options)
        return _response.data

    def refresh_nft_metadata(self, id: str, *, request_options: typing.Optional[RequestOptions] = None) -> None:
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
        None

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )
        client.nf_ts_beta.refresh_nft_metadata(
            id="NFT-abcdefabcdefabcdefabcdefabcdefabcdefabcd",
        )
        """
        _response = self._raw_client.refresh_nft_metadata(id, request_options=request_options)
        return _response.data

    def get_nf_ts(
        self,
        *,
        ids: str,
        page_cursor: typing.Optional[str] = None,
        page_size: typing.Optional[float] = None,
        sort: typing.Optional[typing.Union[GetNfTsRequestSortItem, typing.Sequence[GetNfTsRequestSortItem]]] = None,
        order: typing.Optional[GetNfTsRequestOrder] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> GetNfTsResponse:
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
        GetNfTsResponse


        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )
        client.nf_ts_beta.get_nf_ts(
            ids="ids",
        )
        """
        _response = self._raw_client.get_nf_ts(
            ids=ids,
            page_cursor=page_cursor,
            page_size=page_size,
            sort=sort,
            order=order,
            request_options=request_options,
        )
        return _response.data

    def update_token_ownership_status(
        self,
        id: str,
        *,
        status: UpdateTokenOwnershipStatusDtoStatus,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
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
        None

        Examples
        --------
        from fern.nf_ts_beta import UpdateTokenOwnershipStatusDtoStatus

        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )
        client.nf_ts_beta.update_token_ownership_status(
            id="NFT-abcdefabcdefabcdefabcdefabcdefabcdefabcd",
            status=UpdateTokenOwnershipStatusDtoStatus.LISTED,
        )
        """
        _response = self._raw_client.update_token_ownership_status(id, status=status, request_options=request_options)
        return _response.data


class AsyncNfTsBetaClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawNfTsBetaClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawNfTsBetaClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawNfTsBetaClient
        """
        return self._raw_client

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
    ) -> GetOwnedNfTsResponse:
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
        GetOwnedNfTsResponse


        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.nf_ts_beta.get_owned_nf_ts()


        asyncio.run(main())
        """
        _response = await self._raw_client.get_owned_nf_ts(
            blockchain_descriptor=blockchain_descriptor,
            vault_account_ids=vault_account_ids,
            ids=ids,
            collection_ids=collection_ids,
            page_cursor=page_cursor,
            page_size=page_size,
            sort=sort,
            order=order,
            status=status,
            search=search,
            request_options=request_options,
        )
        return _response.data

    async def refresh_nft_ownership_by_vault(
        self,
        *,
        blockchain_descriptor: RefreshNftOwnershipByVaultRequestBlockchainDescriptor,
        vault_account_id: str,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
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
        None

        Examples
        --------
        import asyncio

        from fern.nf_ts_beta import (
            RefreshNftOwnershipByVaultRequestBlockchainDescriptor,
        )

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.nf_ts_beta.refresh_nft_ownership_by_vault(
                blockchain_descriptor=RefreshNftOwnershipByVaultRequestBlockchainDescriptor.ETH,
                vault_account_id="vaultAccountId",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.refresh_nft_ownership_by_vault(
            blockchain_descriptor=blockchain_descriptor,
            vault_account_id=vault_account_id,
            request_options=request_options,
        )
        return _response.data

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
    ) -> ListOwnedCollectionsResponse:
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
        ListOwnedCollectionsResponse


        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.nf_ts_beta.list_owned_collections()


        asyncio.run(main())
        """
        _response = await self._raw_client.list_owned_collections(
            search=search,
            page_cursor=page_cursor,
            page_size=page_size,
            sort=sort,
            order=order,
            request_options=request_options,
        )
        return _response.data

    async def get_nft(self, id: str, *, request_options: typing.Optional[RequestOptions] = None) -> TokenResponse:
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
        TokenResponse


        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.nf_ts_beta.get_nft(
                id="NFT-abcdefabcdefabcdefabcdefabcdefabcdefabcd",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_nft(id, request_options=request_options)
        return _response.data

    async def refresh_nft_metadata(self, id: str, *, request_options: typing.Optional[RequestOptions] = None) -> None:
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
        None

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.nf_ts_beta.refresh_nft_metadata(
                id="NFT-abcdefabcdefabcdefabcdefabcdefabcdefabcd",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.refresh_nft_metadata(id, request_options=request_options)
        return _response.data

    async def get_nf_ts(
        self,
        *,
        ids: str,
        page_cursor: typing.Optional[str] = None,
        page_size: typing.Optional[float] = None,
        sort: typing.Optional[typing.Union[GetNfTsRequestSortItem, typing.Sequence[GetNfTsRequestSortItem]]] = None,
        order: typing.Optional[GetNfTsRequestOrder] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> GetNfTsResponse:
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
        GetNfTsResponse


        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.nf_ts_beta.get_nf_ts(
                ids="ids",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_nf_ts(
            ids=ids,
            page_cursor=page_cursor,
            page_size=page_size,
            sort=sort,
            order=order,
            request_options=request_options,
        )
        return _response.data

    async def update_token_ownership_status(
        self,
        id: str,
        *,
        status: UpdateTokenOwnershipStatusDtoStatus,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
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
        None

        Examples
        --------
        import asyncio

        from fern.nf_ts_beta import UpdateTokenOwnershipStatusDtoStatus

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.nf_ts_beta.update_token_ownership_status(
                id="NFT-abcdefabcdefabcdefabcdefabcdefabcdefabcd",
                status=UpdateTokenOwnershipStatusDtoStatus.LISTED,
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.update_token_ownership_status(
            id, status=status, request_options=request_options
        )
        return _response.data
