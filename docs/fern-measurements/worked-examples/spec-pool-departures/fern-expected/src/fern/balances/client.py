

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.asset_id import AssetId
from ..types.entry_id import EntryId
from ..types.get_balances_request_category import GetBalancesRequestCategory
from .raw_client import AsyncRawBalancesClient, RawBalancesClient


class BalancesClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawBalancesClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawBalancesClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawBalancesClient
        """
        return self._raw_client

    def get_balances(
        self,
        *,
        height: int,
        asset: typing.Optional[AssetId] = None,
        after: typing.Optional[EntryId] = None,
        category: typing.Optional[GetBalancesRequestCategory] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> str:
        """
        Parameters
        ----------
        height : int

        asset : typing.Optional[AssetId]

        after : typing.Optional[EntryId]

        category : typing.Optional[GetBalancesRequestCategory]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        str
            ok

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            base_url="https://yourhost.com/path/to/api",
        )
        client.balances.get_balances(
            height=7,
            asset="aaaa1111",
            after="aaaa1111",
            category=15,
        )
        """
        _response = self._raw_client.get_balances(
            height=height, asset=asset, after=after, category=category, request_options=request_options
        )
        return _response.data


class AsyncBalancesClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawBalancesClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawBalancesClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawBalancesClient
        """
        return self._raw_client

    async def get_balances(
        self,
        *,
        height: int,
        asset: typing.Optional[AssetId] = None,
        after: typing.Optional[EntryId] = None,
        category: typing.Optional[GetBalancesRequestCategory] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> str:
        """
        Parameters
        ----------
        height : int

        asset : typing.Optional[AssetId]

        after : typing.Optional[EntryId]

        category : typing.Optional[GetBalancesRequestCategory]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        str
            ok

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.balances.get_balances(
                height=7,
                asset="aaaa1111",
                after="aaaa1111",
                category=15,
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_balances(
            height=height, asset=asset, after=after, category=category, request_options=request_options
        )
        return _response.data
