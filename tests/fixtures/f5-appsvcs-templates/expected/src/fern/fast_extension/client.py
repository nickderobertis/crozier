

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.fast_response200 import FastResponse200
from ..types.info import Info
from ..types.settings import Settings
from ..types.settings_schema import SettingsSchema
from .raw_client import AsyncRawFastExtensionClient, RawFastExtensionClient


class FastExtensionClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawFastExtensionClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawFastExtensionClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawFastExtensionClient
        """
        return self._raw_client

    def get_fast_settings(self, *, request_options: typing.Optional[RequestOptions] = None) -> Settings:
        """
        Get an object that represents the current FAST configuration.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Settings
            The FAST Settings configuration.

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.fast_extension.get_fast_settings()
        """
        _response = self._raw_client.get_fast_settings(request_options=request_options)
        return _response.data

    def post_fast_settings(self, *, request_options: typing.Optional[RequestOptions] = None) -> FastResponse200:
        """
        Replace the full FAST configuration with supplied body.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        FastResponse200
            Replace the FAST Settings configuration.

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.fast_extension.post_fast_settings()
        """
        _response = self._raw_client.post_fast_settings(request_options=request_options)
        return _response.data

    def put_fast_settings(self, *, request_options: typing.Optional[RequestOptions] = None) -> FastResponse200:
        """
        Replace the full FAST configuration with supplied body.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        FastResponse200
            Replace the FAST Settings configuration.

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.fast_extension.put_fast_settings()
        """
        _response = self._raw_client.put_fast_settings(request_options=request_options)
        return _response.data

    def delete_fast_settings(self, *, request_options: typing.Optional[RequestOptions] = None) -> FastResponse200:
        """
        Reset FAST configuration to defaults.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        FastResponse200
            Delete/Reset the FAST Settings configuration.

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.fast_extension.delete_fast_settings()
        """
        _response = self._raw_client.delete_fast_settings(request_options=request_options)
        return _response.data

    def patch_fast_settings(self, *, request_options: typing.Optional[RequestOptions] = None) -> FastResponse200:
        """
        Update existing FAST configuration with the supplied body. Allows updates of individual properties.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        FastResponse200
            Update the FAST Settings configuration.

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.fast_extension.patch_fast_settings()
        """
        _response = self._raw_client.patch_fast_settings(request_options=request_options)
        return _response.data

    def get_fast_settings_schema(self, *, request_options: typing.Optional[RequestOptions] = None) -> SettingsSchema:
        """
        Get JSON schema for the /settings endpoint.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        SettingsSchema
            The FAST Settings schema.

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.fast_extension.get_fast_settings_schema()
        """
        _response = self._raw_client.get_fast_settings_schema(request_options=request_options)
        return _response.data

    def get_fast_info(self, *, request_options: typing.Optional[RequestOptions] = None) -> Info:
        """
        This endpoint returns data pertaining to the version of FAST currently in use, as well as loaded Template Sets and other information useful for debug. This endpoint is recommended for use when verifying that FAST is installed and ready to use.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Info
            Information about the extension was gathered successfully

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.fast_extension.get_fast_info()
        """
        _response = self._raw_client.get_fast_info(request_options=request_options)
        return _response.data


class AsyncFastExtensionClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawFastExtensionClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawFastExtensionClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawFastExtensionClient
        """
        return self._raw_client

    async def get_fast_settings(self, *, request_options: typing.Optional[RequestOptions] = None) -> Settings:
        """
        Get an object that represents the current FAST configuration.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Settings
            The FAST Settings configuration.

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.fast_extension.get_fast_settings()


        asyncio.run(main())
        """
        _response = await self._raw_client.get_fast_settings(request_options=request_options)
        return _response.data

    async def post_fast_settings(self, *, request_options: typing.Optional[RequestOptions] = None) -> FastResponse200:
        """
        Replace the full FAST configuration with supplied body.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        FastResponse200
            Replace the FAST Settings configuration.

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.fast_extension.post_fast_settings()


        asyncio.run(main())
        """
        _response = await self._raw_client.post_fast_settings(request_options=request_options)
        return _response.data

    async def put_fast_settings(self, *, request_options: typing.Optional[RequestOptions] = None) -> FastResponse200:
        """
        Replace the full FAST configuration with supplied body.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        FastResponse200
            Replace the FAST Settings configuration.

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.fast_extension.put_fast_settings()


        asyncio.run(main())
        """
        _response = await self._raw_client.put_fast_settings(request_options=request_options)
        return _response.data

    async def delete_fast_settings(self, *, request_options: typing.Optional[RequestOptions] = None) -> FastResponse200:
        """
        Reset FAST configuration to defaults.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        FastResponse200
            Delete/Reset the FAST Settings configuration.

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.fast_extension.delete_fast_settings()


        asyncio.run(main())
        """
        _response = await self._raw_client.delete_fast_settings(request_options=request_options)
        return _response.data

    async def patch_fast_settings(self, *, request_options: typing.Optional[RequestOptions] = None) -> FastResponse200:
        """
        Update existing FAST configuration with the supplied body. Allows updates of individual properties.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        FastResponse200
            Update the FAST Settings configuration.

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.fast_extension.patch_fast_settings()


        asyncio.run(main())
        """
        _response = await self._raw_client.patch_fast_settings(request_options=request_options)
        return _response.data

    async def get_fast_settings_schema(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> SettingsSchema:
        """
        Get JSON schema for the /settings endpoint.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        SettingsSchema
            The FAST Settings schema.

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.fast_extension.get_fast_settings_schema()


        asyncio.run(main())
        """
        _response = await self._raw_client.get_fast_settings_schema(request_options=request_options)
        return _response.data

    async def get_fast_info(self, *, request_options: typing.Optional[RequestOptions] = None) -> Info:
        """
        This endpoint returns data pertaining to the version of FAST currently in use, as well as loaded Template Sets and other information useful for debug. This endpoint is recommended for use when verifying that FAST is installed and ready to use.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Info
            Information about the extension was gathered successfully

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.fast_extension.get_fast_info()


        asyncio.run(main())
        """
        _response = await self._raw_client.get_fast_info(request_options=request_options)
        return _response.data
