

import datetime as dt
import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.category import Category
from ..types.listings_vm import ListingsVm
from ..types.public_status import PublicStatus
from .raw_client import AsyncRawListingsClient, RawListingsClient


OMIT = typing.cast(typing.Any, ...)


class ListingsClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawListingsClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawListingsClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawListingsClient
        """
        return self._raw_client

    def postlistings(
        self,
        *,
        search: typing.Optional[str] = OMIT,
        category: typing.Optional[Category] = OMIT,
        public_status: typing.Optional[PublicStatus] = OMIT,
        delivery_method: typing.Optional[str] = OMIT,
        min_price: typing.Optional[float] = OMIT,
        max_price: typing.Optional[float] = OMIT,
        min_date: typing.Optional[dt.datetime] = OMIT,
        max_date: typing.Optional[dt.datetime] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> ListingsVm:
        """
        Parameters
        ----------
        search : typing.Optional[str]

        category : typing.Optional[Category]

        public_status : typing.Optional[PublicStatus]

        delivery_method : typing.Optional[str]

        min_price : typing.Optional[float]

        max_price : typing.Optional[float]

        min_date : typing.Optional[dt.datetime]

        max_date : typing.Optional[dt.datetime]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ListingsVm


        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
            base_url="https://yourhost.com/path/to/api",
        )
        client.listings.postlistings()
        """
        _response = self._raw_client.postlistings(
            search=search,
            category=category,
            public_status=public_status,
            delivery_method=delivery_method,
            min_price=min_price,
            max_price=max_price,
            min_date=min_date,
            max_date=max_date,
            request_options=request_options,
        )
        return _response.data


class AsyncListingsClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawListingsClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawListingsClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawListingsClient
        """
        return self._raw_client

    async def postlistings(
        self,
        *,
        search: typing.Optional[str] = OMIT,
        category: typing.Optional[Category] = OMIT,
        public_status: typing.Optional[PublicStatus] = OMIT,
        delivery_method: typing.Optional[str] = OMIT,
        min_price: typing.Optional[float] = OMIT,
        max_price: typing.Optional[float] = OMIT,
        min_date: typing.Optional[dt.datetime] = OMIT,
        max_date: typing.Optional[dt.datetime] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> ListingsVm:
        """
        Parameters
        ----------
        search : typing.Optional[str]

        category : typing.Optional[Category]

        public_status : typing.Optional[PublicStatus]

        delivery_method : typing.Optional[str]

        min_price : typing.Optional[float]

        max_price : typing.Optional[float]

        min_date : typing.Optional[dt.datetime]

        max_date : typing.Optional[dt.datetime]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ListingsVm


        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.listings.postlistings()


        asyncio.run(main())
        """
        _response = await self._raw_client.postlistings(
            search=search,
            category=category,
            public_status=public_status,
            delivery_method=delivery_method,
            min_price=min_price,
            max_price=max_price,
            min_date=min_date,
            max_date=max_date,
            request_options=request_options,
        )
        return _response.data
