

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.health import Health
from .raw_client import AsyncRawHealthClient, RawHealthClient
from .types.get_health_live_response import GetHealthLiveResponse


class HealthClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawHealthClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawHealthClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawHealthClient
        """
        return self._raw_client

    def get_health(self, *, request_options: typing.Optional[RequestOptions] = None) -> Health:
        """
        Reports API and database status. Returns 503 when the database is unreachable.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Health
            Service is healthy

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.health.get_health()
        """
        _response = self._raw_client.get_health(request_options=request_options)
        return _response.data

    def get_health_live(self, *, request_options: typing.Optional[RequestOptions] = None) -> GetHealthLiveResponse:
        """
        Reports only that the process is up. Does not query the database, so it stays cheap to poll and won't wake a suspended Neon compute -- used as Railway's healthcheck path.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        GetHealthLiveResponse
            Process is up

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.health.get_health_live()
        """
        _response = self._raw_client.get_health_live(request_options=request_options)
        return _response.data

    def get_docs_openapi_json(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.Dict[str, typing.Any]:
        """
        Returns this OpenAPI document as raw JSON, for tooling and agents that need a fetchable spec URL instead of the rendered Swagger UI at /docs.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.Dict[str, typing.Any]
            OpenAPI 3.0 document

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.health.get_docs_openapi_json()
        """
        _response = self._raw_client.get_docs_openapi_json(request_options=request_options)
        return _response.data


class AsyncHealthClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawHealthClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawHealthClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawHealthClient
        """
        return self._raw_client

    async def get_health(self, *, request_options: typing.Optional[RequestOptions] = None) -> Health:
        """
        Reports API and database status. Returns 503 when the database is unreachable.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Health
            Service is healthy

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.health.get_health()


        asyncio.run(main())
        """
        _response = await self._raw_client.get_health(request_options=request_options)
        return _response.data

    async def get_health_live(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> GetHealthLiveResponse:
        """
        Reports only that the process is up. Does not query the database, so it stays cheap to poll and won't wake a suspended Neon compute -- used as Railway's healthcheck path.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        GetHealthLiveResponse
            Process is up

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.health.get_health_live()


        asyncio.run(main())
        """
        _response = await self._raw_client.get_health_live(request_options=request_options)
        return _response.data

    async def get_docs_openapi_json(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.Dict[str, typing.Any]:
        """
        Returns this OpenAPI document as raw JSON, for tooling and agents that need a fetchable spec URL instead of the rendered Swagger UI at /docs.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.Dict[str, typing.Any]
            OpenAPI 3.0 document

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.health.get_docs_openapi_json()


        asyncio.run(main())
        """
        _response = await self._raw_client.get_docs_openapi_json(request_options=request_options)
        return _response.data
