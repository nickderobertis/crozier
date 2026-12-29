

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.balances_response import BalancesResponse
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

    def get(
        self,
        *,
        as_of_time: typing.Optional[str] = None,
        currency_code: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> BalancesResponse:
        """
        List all balances. Specify date time to list balances for that time that appear in the response.<blockquote><strong>Notes:</strong> <ul><li>It takes a maximum of three hours for balances to appear in the list balances call.</li><li>This call lists balances upto the previous three years.</li></ul></blockquote>

        Parameters
        ----------
        as_of_time : typing.Optional[str]
            List balances in the response at the date time provided, will return the last refreshed balance in the system when not provided.

        currency_code : typing.Optional[str]
            Filters the transactions in the response by a [three-character ISO-4217 currency code](/api/rest/reference/currency-codes/) for the PayPal transaction currency.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        BalancesResponse
            A successful request returns the HTTP `200 OK` status code and a JSON response body that lists balances .

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.balances.get()
        """
        _response = self._raw_client.get(
            as_of_time=as_of_time, currency_code=currency_code, request_options=request_options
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

    async def get(
        self,
        *,
        as_of_time: typing.Optional[str] = None,
        currency_code: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> BalancesResponse:
        """
        List all balances. Specify date time to list balances for that time that appear in the response.<blockquote><strong>Notes:</strong> <ul><li>It takes a maximum of three hours for balances to appear in the list balances call.</li><li>This call lists balances upto the previous three years.</li></ul></blockquote>

        Parameters
        ----------
        as_of_time : typing.Optional[str]
            List balances in the response at the date time provided, will return the last refreshed balance in the system when not provided.

        currency_code : typing.Optional[str]
            Filters the transactions in the response by a [three-character ISO-4217 currency code](/api/rest/reference/currency-codes/) for the PayPal transaction currency.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        BalancesResponse
            A successful request returns the HTTP `200 OK` status code and a JSON response body that lists balances .

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.balances.get()


        asyncio.run(main())
        """
        _response = await self._raw_client.get(
            as_of_time=as_of_time, currency_code=currency_code, request_options=request_options
        )
        return _response.data
