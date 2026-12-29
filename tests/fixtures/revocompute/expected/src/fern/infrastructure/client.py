

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.infrastructure_readiness import InfrastructureReadiness
from .raw_client import AsyncRawInfrastructureClient, RawInfrastructureClient


class InfrastructureClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawInfrastructureClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawInfrastructureClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawInfrastructureClient
        """
        return self._raw_client

    def get_infrastructure_readiness(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> InfrastructureReadiness:
        """
        Returns a safe grouped projection for authenticated users. Administrators also receive component evidence. Infrastructure readiness is independent from Runner readiness and transient capacity.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        InfrastructureReadiness
            Current infrastructure evidence

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )
        client.infrastructure.get_infrastructure_readiness()
        """
        _response = self._raw_client.get_infrastructure_readiness(request_options=request_options)
        return _response.data

    def refresh_infrastructure_readiness(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> InfrastructureReadiness:
        """
        Admin-only manual execution of all bounded infrastructure probes.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        InfrastructureReadiness
            Fresh detailed infrastructure evidence

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )
        client.infrastructure.refresh_infrastructure_readiness()
        """
        _response = self._raw_client.refresh_infrastructure_readiness(request_options=request_options)
        return _response.data


class AsyncInfrastructureClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawInfrastructureClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawInfrastructureClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawInfrastructureClient
        """
        return self._raw_client

    async def get_infrastructure_readiness(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> InfrastructureReadiness:
        """
        Returns a safe grouped projection for authenticated users. Administrators also receive component evidence. Infrastructure readiness is independent from Runner readiness and transient capacity.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        InfrastructureReadiness
            Current infrastructure evidence

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.infrastructure.get_infrastructure_readiness()


        asyncio.run(main())
        """
        _response = await self._raw_client.get_infrastructure_readiness(request_options=request_options)
        return _response.data

    async def refresh_infrastructure_readiness(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> InfrastructureReadiness:
        """
        Admin-only manual execution of all bounded infrastructure probes.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        InfrastructureReadiness
            Fresh detailed infrastructure evidence

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.infrastructure.refresh_infrastructure_readiness()


        asyncio.run(main())
        """
        _response = await self._raw_client.refresh_infrastructure_readiness(request_options=request_options)
        return _response.data
