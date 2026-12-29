

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.app_configuration_decryption_response import AppConfigurationDecryptionResponse
from ..types.app_configuration_list_response import AppConfigurationListResponse
from ..types.app_configuration_response import AppConfigurationResponse
from ..types.json_value import JsonValue
from .raw_client import AsyncRawAppConfigureClient, RawAppConfigureClient


OMIT = typing.cast(typing.Any, ...)


class AppConfigureClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawAppConfigureClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawAppConfigureClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawAppConfigureClient
        """
        return self._raw_client

    def ankole_web_app_configuration_controller_index(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AppConfigurationListResponse:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AppConfigurationListResponse
            AppConfigure entries

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.app_configure.ankole_web_app_configuration_controller_index()
        """
        _response = self._raw_client.ankole_web_app_configuration_controller_index(request_options=request_options)
        return _response.data

    def ankole_web_app_configuration_controller_decrypt(
        self, key: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AppConfigurationDecryptionResponse:
        """
        Parameters
        ----------
        key : str


        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AppConfigurationDecryptionResponse
            Decrypted value

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.app_configure.ankole_web_app_configuration_controller_decrypt(
            key="key",
        )
        """
        _response = self._raw_client.ankole_web_app_configuration_controller_decrypt(
            key, request_options=request_options
        )
        return _response.data

    def ankole_web_app_configuration_controller_show(
        self, key: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AppConfigurationResponse:
        """
        Parameters
        ----------
        key : str


        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AppConfigurationResponse
            AppConfigure entry

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.app_configure.ankole_web_app_configuration_controller_show(
            key="key",
        )
        """
        _response = self._raw_client.ankole_web_app_configuration_controller_show(key, request_options=request_options)
        return _response.data

    def ankole_web_app_configuration_controller_update(
        self,
        key: str,
        *,
        value: typing.Optional[JsonValue] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AppConfigurationResponse:
        """
        Parameters
        ----------
        key : str


        value : typing.Optional[JsonValue]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AppConfigurationResponse
            AppConfigure entry

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.app_configure.ankole_web_app_configuration_controller_update(
            key="key",
        )
        """
        _response = self._raw_client.ankole_web_app_configuration_controller_update(
            key, value=value, request_options=request_options
        )
        return _response.data

    def ankole_web_app_configuration_controller_delete(
        self, key: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AppConfigurationResponse:
        """
        Parameters
        ----------
        key : str


        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AppConfigurationResponse
            AppConfigure entry

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.app_configure.ankole_web_app_configuration_controller_delete(
            key="key",
        )
        """
        _response = self._raw_client.ankole_web_app_configuration_controller_delete(
            key, request_options=request_options
        )
        return _response.data


class AsyncAppConfigureClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawAppConfigureClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawAppConfigureClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawAppConfigureClient
        """
        return self._raw_client

    async def ankole_web_app_configuration_controller_index(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AppConfigurationListResponse:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AppConfigurationListResponse
            AppConfigure entries

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.app_configure.ankole_web_app_configuration_controller_index()


        asyncio.run(main())
        """
        _response = await self._raw_client.ankole_web_app_configuration_controller_index(
            request_options=request_options
        )
        return _response.data

    async def ankole_web_app_configuration_controller_decrypt(
        self, key: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AppConfigurationDecryptionResponse:
        """
        Parameters
        ----------
        key : str


        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AppConfigurationDecryptionResponse
            Decrypted value

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.app_configure.ankole_web_app_configuration_controller_decrypt(
                key="key",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.ankole_web_app_configuration_controller_decrypt(
            key, request_options=request_options
        )
        return _response.data

    async def ankole_web_app_configuration_controller_show(
        self, key: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AppConfigurationResponse:
        """
        Parameters
        ----------
        key : str


        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AppConfigurationResponse
            AppConfigure entry

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.app_configure.ankole_web_app_configuration_controller_show(
                key="key",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.ankole_web_app_configuration_controller_show(
            key, request_options=request_options
        )
        return _response.data

    async def ankole_web_app_configuration_controller_update(
        self,
        key: str,
        *,
        value: typing.Optional[JsonValue] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AppConfigurationResponse:
        """
        Parameters
        ----------
        key : str


        value : typing.Optional[JsonValue]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AppConfigurationResponse
            AppConfigure entry

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.app_configure.ankole_web_app_configuration_controller_update(
                key="key",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.ankole_web_app_configuration_controller_update(
            key, value=value, request_options=request_options
        )
        return _response.data

    async def ankole_web_app_configuration_controller_delete(
        self, key: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AppConfigurationResponse:
        """
        Parameters
        ----------
        key : str


        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AppConfigurationResponse
            AppConfigure entry

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.app_configure.ankole_web_app_configuration_controller_delete(
                key="key",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.ankole_web_app_configuration_controller_delete(
            key, request_options=request_options
        )
        return _response.data
