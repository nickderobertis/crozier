

import datetime as dt
import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.conversation_rate import ConversationRate
from ..types.currency import Currency
from .raw_client import AsyncRawCurrencyClient, RawCurrencyClient


class CurrencyClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawCurrencyClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawCurrencyClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawCurrencyClient
        """
        return self._raw_client

    def get_conversion_rate(
        self,
        *,
        from_: Currency,
        to: Currency,
        date: typing.Optional[dt.date] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> ConversationRate:
        """
        Return with the exchange value of given currencies.

        Parameters
        ----------
        from_ : Currency

        to : Currency

        date : typing.Optional[dt.date]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ConversationRate
            Currencies exchange rate returned.

        Examples
        --------
        from fern import Currency, FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
        )
        client.currency.get_conversion_rate(
            from_=Currency.AED,
            to=Currency.AED,
        )
        """
        _response = self._raw_client.get_conversion_rate(from_=from_, to=to, date=date, request_options=request_options)
        return _response.data


class AsyncCurrencyClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawCurrencyClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawCurrencyClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawCurrencyClient
        """
        return self._raw_client

    async def get_conversion_rate(
        self,
        *,
        from_: Currency,
        to: Currency,
        date: typing.Optional[dt.date] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> ConversationRate:
        """
        Return with the exchange value of given currencies.

        Parameters
        ----------
        from_ : Currency

        to : Currency

        date : typing.Optional[dt.date]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ConversationRate
            Currencies exchange rate returned.

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi, Currency

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.currency.get_conversion_rate(
                from_=Currency.AED,
                to=Currency.AED,
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_conversion_rate(
            from_=from_, to=to, date=date, request_options=request_options
        )
        return _response.data
