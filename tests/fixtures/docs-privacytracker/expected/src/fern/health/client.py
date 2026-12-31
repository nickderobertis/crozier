

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.health_response import HealthResponse
from ..types.ready_response import ReadyResponse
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

    def liveness_probe(self, *, request_options: typing.Optional[RequestOptions] = None) -> HealthResponse:
        """
        Returns 200 with `{ status: "ok" }` whenever the process is responding and a one-row SQLite ping succeeds; 503 with `{ status: "degraded" }` otherwise. Used for cheap uptime checks.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HealthResponse
            Process is alive.

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            auditor_admin_token="YOUR_AUDITOR_ADMIN_TOKEN",
            api_key="YOUR_API_KEY",
        )
        client.health.liveness_probe()
        """
        _response = self._raw_client.liveness_probe(request_options=request_options)
        return _response.data

    def readiness_probe(self, *, request_options: typing.Optional[RequestOptions] = None) -> ReadyResponse:
        """
        Returns 200 with `{ status: "ready" }` only when the database is
        reachable **and** the data directory is writable; otherwise 503 with
        `{ status: "not_ready" }` and the failing entries in `checks`. Used by
        container healthchecks and reverse-proxy readiness gates.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ReadyResponse
            Healthy.

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            auditor_admin_token="YOUR_AUDITOR_ADMIN_TOKEN",
            api_key="YOUR_API_KEY",
        )
        client.health.readiness_probe()
        """
        _response = self._raw_client.readiness_probe(request_options=request_options)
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

    async def liveness_probe(self, *, request_options: typing.Optional[RequestOptions] = None) -> HealthResponse:
        """
        Returns 200 with `{ status: "ok" }` whenever the process is responding and a one-row SQLite ping succeeds; 503 with `{ status: "degraded" }` otherwise. Used for cheap uptime checks.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HealthResponse
            Process is alive.

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            auditor_admin_token="YOUR_AUDITOR_ADMIN_TOKEN",
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.health.liveness_probe()


        asyncio.run(main())
        """
        _response = await self._raw_client.liveness_probe(request_options=request_options)
        return _response.data

    async def readiness_probe(self, *, request_options: typing.Optional[RequestOptions] = None) -> ReadyResponse:
        """
        Returns 200 with `{ status: "ready" }` only when the database is
        reachable **and** the data directory is writable; otherwise 503 with
        `{ status: "not_ready" }` and the failing entries in `checks`. Used by
        container healthchecks and reverse-proxy readiness gates.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ReadyResponse
            Healthy.

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            auditor_admin_token="YOUR_AUDITOR_ADMIN_TOKEN",
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.health.readiness_probe()


        asyncio.run(main())
        """
        _response = await self._raw_client.readiness_probe(request_options=request_options)
        return _response.data
