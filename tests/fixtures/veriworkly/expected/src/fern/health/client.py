

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.health_liveness_response import HealthLivenessResponse
from ..types.health_ready_response import HealthReadyResponse
from .raw_client import AsyncRawHealthClient, RawHealthClient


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

    def check(self, *, request_options: typing.Optional[RequestOptions] = None) -> HealthLivenessResponse:
        """
        Lightweight liveness probe. Confirms the API process is up and responding.

        It deliberately touches **no** external dependency — no database query, no Redis command — so
        that frequent uptime polling does not keep database compute awake. It therefore cannot report
        on PostgreSQL or Redis, and never returns `503`. For dependency health use
        `GET /api/v1/health/ready`.

        This is the only truly public endpoint on the API: it requires no session, no API key, and no
        first-party origin.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HealthLivenessResponse
            Server is healthy

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
        )
        client.health.check()
        """
        _response = self._raw_client.check(request_options=request_options)
        return _response.data

    def ready(self, *, request_options: typing.Optional[RequestOptions] = None) -> HealthReadyResponse:
        """
        Deep readiness probe for deploy gates and manual diagnostics. Runs a `SELECT 1` against
        PostgreSQL and a `PING` against Redis, and returns `503` if either is unreachable.

        Because it wakes database compute on every call, prefer `GET /api/v1/health` for routine
        uptime monitoring. Like the liveness probe, it requires no authentication.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HealthReadyResponse
            Database and Redis are both reachable

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
        )
        client.health.ready()
        """
        _response = self._raw_client.ready(request_options=request_options)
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

    async def check(self, *, request_options: typing.Optional[RequestOptions] = None) -> HealthLivenessResponse:
        """
        Lightweight liveness probe. Confirms the API process is up and responding.

        It deliberately touches **no** external dependency — no database query, no Redis command — so
        that frequent uptime polling does not keep database compute awake. It therefore cannot report
        on PostgreSQL or Redis, and never returns `503`. For dependency health use
        `GET /api/v1/health/ready`.

        This is the only truly public endpoint on the API: it requires no session, no API key, and no
        first-party origin.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HealthLivenessResponse
            Server is healthy

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.health.check()


        asyncio.run(main())
        """
        _response = await self._raw_client.check(request_options=request_options)
        return _response.data

    async def ready(self, *, request_options: typing.Optional[RequestOptions] = None) -> HealthReadyResponse:
        """
        Deep readiness probe for deploy gates and manual diagnostics. Runs a `SELECT 1` against
        PostgreSQL and a `PING` against Redis, and returns `503` if either is unreachable.

        Because it wakes database compute on every call, prefer `GET /api/v1/health` for routine
        uptime monitoring. Like the liveness probe, it requires no authentication.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HealthReadyResponse
            Database and Redis are both reachable

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.health.ready()


        asyncio.run(main())
        """
        _response = await self._raw_client.ready(request_options=request_options)
        return _response.data
