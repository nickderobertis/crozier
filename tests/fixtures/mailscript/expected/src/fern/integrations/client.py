

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.get_all_integrations_response import GetAllIntegrationsResponse
from .raw_client import AsyncRawIntegrationsClient, RawIntegrationsClient


class IntegrationsClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawIntegrationsClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawIntegrationsClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawIntegrationsClient
        """
        return self._raw_client

    def get_all_integrations(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> GetAllIntegrationsResponse:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        GetAllIntegrationsResponse
            Successful operation

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.integrations.get_all_integrations()
        """
        _response = self._raw_client.get_all_integrations(request_options=request_options)
        return _response.data

    def delete_integration(self, integration: str, *, request_options: typing.Optional[RequestOptions] = None) -> None:
        """
        Parameters
        ----------
        integration : str
            ID of the integration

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
        client.integrations.delete_integration(
            integration="integration",
        )
        """
        _response = self._raw_client.delete_integration(integration, request_options=request_options)
        return _response.data


class AsyncIntegrationsClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawIntegrationsClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawIntegrationsClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawIntegrationsClient
        """
        return self._raw_client

    async def get_all_integrations(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> GetAllIntegrationsResponse:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        GetAllIntegrationsResponse
            Successful operation

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.integrations.get_all_integrations()


        asyncio.run(main())
        """
        _response = await self._raw_client.get_all_integrations(request_options=request_options)
        return _response.data

    async def delete_integration(
        self, integration: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> None:
        """
        Parameters
        ----------
        integration : str
            ID of the integration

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
            await client.integrations.delete_integration(
                integration="integration",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.delete_integration(integration, request_options=request_options)
        return _response.data
