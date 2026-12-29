

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from .raw_client import AsyncRawPortfoliosClient, RawPortfoliosClient


class PortfoliosClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawPortfoliosClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawPortfoliosClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawPortfoliosClient
        """
        return self._raw_client

    def delete_a_portfolio(self, id: str, *, request_options: typing.Optional[RequestOptions] = None) -> None:
        """
        Delete a portfolio by its unique identifier

        Parameters
        ----------
        id : str
            Portfolio ID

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
        client.portfolios.delete_a_portfolio(
            id="id",
        )
        """
        _response = self._raw_client.delete_a_portfolio(id, request_options=request_options)
        return _response.data


class AsyncPortfoliosClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawPortfoliosClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawPortfoliosClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawPortfoliosClient
        """
        return self._raw_client

    async def delete_a_portfolio(self, id: str, *, request_options: typing.Optional[RequestOptions] = None) -> None:
        """
        Delete a portfolio by its unique identifier

        Parameters
        ----------
        id : str
            Portfolio ID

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
            await client.portfolios.delete_a_portfolio(
                id="id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.delete_a_portfolio(id, request_options=request_options)
        return _response.data
