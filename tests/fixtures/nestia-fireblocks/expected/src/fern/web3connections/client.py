

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.create_connection_response import CreateConnectionResponse
from ..types.get_connections_response import GetConnectionsResponse
from ..types.get_request_filter import GetRequestFilter
from .raw_client import AsyncRawWeb3ConnectionsClient, RawWeb3ConnectionsClient
from .types.create_connection_request_fee_level import CreateConnectionRequestFeeLevel
from .types.get_request_order import GetRequestOrder
from .types.get_request_sort import GetRequestSort


OMIT = typing.cast(typing.Any, ...)


class Web3ConnectionsClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawWeb3ConnectionsClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawWeb3ConnectionsClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawWeb3ConnectionsClient
        """
        return self._raw_client

    def get(
        self,
        *,
        order: typing.Optional[GetRequestOrder] = None,
        filter: typing.Optional[GetRequestFilter] = None,
        sort: typing.Optional[GetRequestSort] = None,
        page_size: typing.Optional[float] = None,
        next: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> GetConnectionsResponse:
        """
        Get open Web3 connections.

        Parameters
        ----------
        order : typing.Optional[GetRequestOrder]
            List order; ascending or descending.

        filter : typing.Optional[GetRequestFilter]
            Parsed filter object

        sort : typing.Optional[GetRequestSort]
            Property to sort Web3 connections by.

        page_size : typing.Optional[float]
            Amount of results to return in the next page.

        next : typing.Optional[str]
            Cursor to the next page

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        GetConnectionsResponse


        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )
        client.web3connections.get()
        """
        _response = self._raw_client.get(
            order=order, filter=filter, sort=sort, page_size=page_size, next=next, request_options=request_options
        )
        return _response.data

    def create(
        self,
        *,
        vault_account_id: float,
        fee_level: CreateConnectionRequestFeeLevel,
        uri: str,
        chain_ids: typing.Sequence[str],
        request_options: typing.Optional[RequestOptions] = None,
    ) -> CreateConnectionResponse:
        """
        Initiate a new Web3 connection.

        * Note: After this succeeds, make a request to `PUT /v1/connections/wc/{id}` (below) to approve or reject the new Web3 connection.

        Parameters
        ----------
        vault_account_id : float
            The ID of the vault to connect to the Web3 connection.

        fee_level : CreateConnectionRequestFeeLevel
            The default fee level. Valid values are `MEDIUM` and `HIGH`.

        uri : str
            The WalletConnect uri provided by the dapp.

        chain_ids : typing.Sequence[str]
            The ID of the blockchain network used in the Web3 connection.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        CreateConnectionResponse
            Web3 connection initiated successfully

        Examples
        --------
        from fern.web3connections import CreateConnectionRequestFeeLevel

        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )
        client.web3connections.create(
            vault_account_id=1.0,
            fee_level=CreateConnectionRequestFeeLevel.MEDIUM,
            uri="wc:77752975-906f-48f5-b59f-047826ee947e@1?bridge=https%3A%2F%2F0.bridge.walletconnect.org&key=64be99adc6086b7a729b0ec8c7e1f174927ab92e84f5c6f9527050225344a637",
            chain_ids=["ETH", "ETH_TEST"],
        )
        """
        _response = self._raw_client.create(
            vault_account_id=vault_account_id,
            fee_level=fee_level,
            uri=uri,
            chain_ids=chain_ids,
            request_options=request_options,
        )
        return _response.data

    def submit(self, id: str, *, approve: bool, request_options: typing.Optional[RequestOptions] = None) -> None:
        """
        Submit a response to *approve* or *reject* an initiated Web3 connection.
        * Note: This call is used to complete your `POST /v1/connections/wc/` request.

        After this succeeds, your new Web3 connection is created and functioning.

        Parameters
        ----------
        id : str
            The ID of the initiated Web3 connection to approve.

        approve : bool
            Approval of the initiated Web3 connection.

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
        client.web3connections.submit(
            id="id",
            approve=True,
        )
        """
        _response = self._raw_client.submit(id, approve=approve, request_options=request_options)
        return _response.data

    def remove(self, id: str, *, request_options: typing.Optional[RequestOptions] = None) -> None:
        """
        Remove a Web3 connection

        Parameters
        ----------
        id : str
            The ID of the existing Web3 connection to remove.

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
        client.web3connections.remove(
            id="id",
        )
        """
        _response = self._raw_client.remove(id, request_options=request_options)
        return _response.data


class AsyncWeb3ConnectionsClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawWeb3ConnectionsClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawWeb3ConnectionsClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawWeb3ConnectionsClient
        """
        return self._raw_client

    async def get(
        self,
        *,
        order: typing.Optional[GetRequestOrder] = None,
        filter: typing.Optional[GetRequestFilter] = None,
        sort: typing.Optional[GetRequestSort] = None,
        page_size: typing.Optional[float] = None,
        next: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> GetConnectionsResponse:
        """
        Get open Web3 connections.

        Parameters
        ----------
        order : typing.Optional[GetRequestOrder]
            List order; ascending or descending.

        filter : typing.Optional[GetRequestFilter]
            Parsed filter object

        sort : typing.Optional[GetRequestSort]
            Property to sort Web3 connections by.

        page_size : typing.Optional[float]
            Amount of results to return in the next page.

        next : typing.Optional[str]
            Cursor to the next page

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        GetConnectionsResponse


        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.web3connections.get()


        asyncio.run(main())
        """
        _response = await self._raw_client.get(
            order=order, filter=filter, sort=sort, page_size=page_size, next=next, request_options=request_options
        )
        return _response.data

    async def create(
        self,
        *,
        vault_account_id: float,
        fee_level: CreateConnectionRequestFeeLevel,
        uri: str,
        chain_ids: typing.Sequence[str],
        request_options: typing.Optional[RequestOptions] = None,
    ) -> CreateConnectionResponse:
        """
        Initiate a new Web3 connection.

        * Note: After this succeeds, make a request to `PUT /v1/connections/wc/{id}` (below) to approve or reject the new Web3 connection.

        Parameters
        ----------
        vault_account_id : float
            The ID of the vault to connect to the Web3 connection.

        fee_level : CreateConnectionRequestFeeLevel
            The default fee level. Valid values are `MEDIUM` and `HIGH`.

        uri : str
            The WalletConnect uri provided by the dapp.

        chain_ids : typing.Sequence[str]
            The ID of the blockchain network used in the Web3 connection.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        CreateConnectionResponse
            Web3 connection initiated successfully

        Examples
        --------
        import asyncio

        from fern.web3connections import CreateConnectionRequestFeeLevel

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.web3connections.create(
                vault_account_id=1.0,
                fee_level=CreateConnectionRequestFeeLevel.MEDIUM,
                uri="wc:77752975-906f-48f5-b59f-047826ee947e@1?bridge=https%3A%2F%2F0.bridge.walletconnect.org&key=64be99adc6086b7a729b0ec8c7e1f174927ab92e84f5c6f9527050225344a637",
                chain_ids=["ETH", "ETH_TEST"],
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.create(
            vault_account_id=vault_account_id,
            fee_level=fee_level,
            uri=uri,
            chain_ids=chain_ids,
            request_options=request_options,
        )
        return _response.data

    async def submit(self, id: str, *, approve: bool, request_options: typing.Optional[RequestOptions] = None) -> None:
        """
        Submit a response to *approve* or *reject* an initiated Web3 connection.
        * Note: This call is used to complete your `POST /v1/connections/wc/` request.

        After this succeeds, your new Web3 connection is created and functioning.

        Parameters
        ----------
        id : str
            The ID of the initiated Web3 connection to approve.

        approve : bool
            Approval of the initiated Web3 connection.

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
            await client.web3connections.submit(
                id="id",
                approve=True,
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.submit(id, approve=approve, request_options=request_options)
        return _response.data

    async def remove(self, id: str, *, request_options: typing.Optional[RequestOptions] = None) -> None:
        """
        Remove a Web3 connection

        Parameters
        ----------
        id : str
            The ID of the existing Web3 connection to remove.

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
            await client.web3connections.remove(
                id="id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.remove(id, request_options=request_options)
        return _response.data
