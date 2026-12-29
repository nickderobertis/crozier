

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from .raw_client import AsyncRawArrivalClient, RawArrivalClient


OMIT = typing.cast(typing.Any, ...)


class ArrivalClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawArrivalClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawArrivalClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawArrivalClient
        """
        return self._raw_client

    def record_arrival(
        self,
        *,
        landing_path: typing.Optional[str] = OMIT,
        source_host: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        A product where a person signs in records the website that referred them and the page they first landed on, once. `source_host` is a host name and `landing_path` a path on the product, with no query and no fragment; a value of any other form is dropped, and either may be empty. The person's record is written only when they have none, so the first sign-in that carried a source is the one kept, and the answer is 204 whatever was kept. The platform shows it only when it was written within ten minutes of the account's creation. Only a person's own sign-in records an arrival: a hosted agent's, a service account's and a key's token are refused.

        Parameters
        ----------
        landing_path : typing.Optional[str]

        source_host : typing.Optional[str]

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
        client.arrival.record_arrival(
            landing_path="/blog/why-latere",
            source_host="news.ycombinator.com",
        )
        """
        _response = self._raw_client.record_arrival(
            landing_path=landing_path, source_host=source_host, request_options=request_options
        )
        return _response.data


class AsyncArrivalClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawArrivalClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawArrivalClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawArrivalClient
        """
        return self._raw_client

    async def record_arrival(
        self,
        *,
        landing_path: typing.Optional[str] = OMIT,
        source_host: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        A product where a person signs in records the website that referred them and the page they first landed on, once. `source_host` is a host name and `landing_path` a path on the product, with no query and no fragment; a value of any other form is dropped, and either may be empty. The person's record is written only when they have none, so the first sign-in that carried a source is the one kept, and the answer is 204 whatever was kept. The platform shows it only when it was written within ten minutes of the account's creation. Only a person's own sign-in records an arrival: a hosted agent's, a service account's and a key's token are refused.

        Parameters
        ----------
        landing_path : typing.Optional[str]

        source_host : typing.Optional[str]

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
            await client.arrival.record_arrival(
                landing_path="/blog/why-latere",
                source_host="news.ycombinator.com",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.record_arrival(
            landing_path=landing_path, source_host=source_host, request_options=request_options
        )
        return _response.data
