

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.rate_card import RateCard
from .raw_client import AsyncRawCatalogClient, RawCatalogClient


OMIT = typing.cast(typing.Any, ...)


class CatalogClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawCatalogClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawCatalogClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawCatalogClient
        """
        return self._raw_client

    def create_addon(
        self, *, rate_cards: typing.Sequence[RateCard], request_options: typing.Optional[RequestOptions] = None
    ) -> None:
        """
        Parameters
        ----------
        rate_cards : typing.Sequence[RateCard]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import FernApi, RateCard_FlatFee

        client = FernApi(
            base_url="https://yourhost.com/path/to/api",
        )
        client.catalog.create_addon(
            rate_cards=[
                RateCard_FlatFee(
                    key="seat",
                )
            ],
        )
        """
        _response = self._raw_client.create_addon(rate_cards=rate_cards, request_options=request_options)
        return _response.data


class AsyncCatalogClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawCatalogClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawCatalogClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawCatalogClient
        """
        return self._raw_client

    async def create_addon(
        self, *, rate_cards: typing.Sequence[RateCard], request_options: typing.Optional[RequestOptions] = None
    ) -> None:
        """
        Parameters
        ----------
        rate_cards : typing.Sequence[RateCard]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi, RateCard_FlatFee

        client = AsyncFernApi(
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.catalog.create_addon(
                rate_cards=[
                    RateCard_FlatFee(
                        key="seat",
                    )
                ],
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.create_addon(rate_cards=rate_cards, request_options=request_options)
        return _response.data
