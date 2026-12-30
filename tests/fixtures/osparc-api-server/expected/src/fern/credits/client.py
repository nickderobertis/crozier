

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.get_credit_price_legacy import GetCreditPriceLegacy
from .raw_client import AsyncRawCreditsClient, RawCreditsClient


class CreditsClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawCreditsClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawCreditsClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawCreditsClient
        """
        return self._raw_client

    def get_credits_price(self, *, request_options: typing.Optional[RequestOptions] = None) -> GetCreditPriceLegacy:
        """
        New in *version 0.6*

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        GetCreditPriceLegacy
            Successful Response

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            username="YOUR_USERNAME",
            password="YOUR_PASSWORD",
            base_url="https://yourhost.com/path/to/api",
        )
        client.credits.get_credits_price()
        """
        _response = self._raw_client.get_credits_price(request_options=request_options)
        return _response.data


class AsyncCreditsClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawCreditsClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawCreditsClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawCreditsClient
        """
        return self._raw_client

    async def get_credits_price(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> GetCreditPriceLegacy:
        """
        New in *version 0.6*

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        GetCreditPriceLegacy
            Successful Response

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            username="YOUR_USERNAME",
            password="YOUR_PASSWORD",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.credits.get_credits_price()


        asyncio.run(main())
        """
        _response = await self._raw_client.get_credits_price(request_options=request_options)
        return _response.data
