

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.public_config_dto import PublicConfigDto
from .raw_client import AsyncRawConfigPublicClient, RawConfigPublicClient


class ConfigPublicClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawConfigPublicClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawConfigPublicClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawConfigPublicClient
        """
        return self._raw_client

    def get_public_config(self, *, request_options: typing.Optional[RequestOptions] = None) -> PublicConfigDto:
        """
        Retrieve the system configuration properties that are visible to everyone.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        PublicConfigDto


        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )
        client.config_public.get_public_config()
        """
        _response = self._raw_client.get_public_config(request_options=request_options)
        return _response.data

    def get_public_config_defaults(self, *, request_options: typing.Optional[RequestOptions] = None) -> PublicConfigDto:
        """
        Retrieve the default value of the configuration properties that are visible to everyone.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        PublicConfigDto


        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )
        client.config_public.get_public_config_defaults()
        """
        _response = self._raw_client.get_public_config_defaults(request_options=request_options)
        return _response.data


class AsyncConfigPublicClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawConfigPublicClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawConfigPublicClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawConfigPublicClient
        """
        return self._raw_client

    async def get_public_config(self, *, request_options: typing.Optional[RequestOptions] = None) -> PublicConfigDto:
        """
        Retrieve the system configuration properties that are visible to everyone.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        PublicConfigDto


        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.config_public.get_public_config()


        asyncio.run(main())
        """
        _response = await self._raw_client.get_public_config(request_options=request_options)
        return _response.data

    async def get_public_config_defaults(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> PublicConfigDto:
        """
        Retrieve the default value of the configuration properties that are visible to everyone.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        PublicConfigDto


        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.config_public.get_public_config_defaults()


        asyncio.run(main())
        """
        _response = await self._raw_client.get_public_config_defaults(request_options=request_options)
        return _response.data
