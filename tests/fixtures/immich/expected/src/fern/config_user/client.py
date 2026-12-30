

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.user_config_dto import UserConfigDto
from .raw_client import AsyncRawConfigUserClient, RawConfigUserClient


class ConfigUserClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawConfigUserClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawConfigUserClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawConfigUserClient
        """
        return self._raw_client

    def get_user_config(self, *, request_options: typing.Optional[RequestOptions] = None) -> UserConfigDto:
        """
        Retrieve the system configuration properties that are visible to logged in users.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        UserConfigDto


        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )
        client.config_user.get_user_config()
        """
        _response = self._raw_client.get_user_config(request_options=request_options)
        return _response.data

    def get_user_config_defaults(self, *, request_options: typing.Optional[RequestOptions] = None) -> UserConfigDto:
        """
        Retrieve the default value of the configuration properties that are visible to logged in users.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        UserConfigDto


        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )
        client.config_user.get_user_config_defaults()
        """
        _response = self._raw_client.get_user_config_defaults(request_options=request_options)
        return _response.data


class AsyncConfigUserClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawConfigUserClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawConfigUserClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawConfigUserClient
        """
        return self._raw_client

    async def get_user_config(self, *, request_options: typing.Optional[RequestOptions] = None) -> UserConfigDto:
        """
        Retrieve the system configuration properties that are visible to logged in users.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        UserConfigDto


        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.config_user.get_user_config()


        asyncio.run(main())
        """
        _response = await self._raw_client.get_user_config(request_options=request_options)
        return _response.data

    async def get_user_config_defaults(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> UserConfigDto:
        """
        Retrieve the default value of the configuration properties that are visible to logged in users.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        UserConfigDto


        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.config_user.get_user_config_defaults()


        asyncio.run(main())
        """
        _response = await self._raw_client.get_user_config_defaults(request_options=request_options)
        return _response.data
