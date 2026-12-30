

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.api_response_boolean import ApiResponseBoolean
from ..types.api_response_collection_plugin_info import ApiResponseCollectionPluginInfo
from .raw_client import AsyncRawPluginManagerApiClient, RawPluginManagerApiClient


class PluginManagerApiClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawPluginManagerApiClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawPluginManagerApiClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawPluginManagerApiClient
        """
        return self._raw_client

    def change_plugin_started_status(
        self, *, name: str, status: bool, request_options: typing.Optional[RequestOptions] = None
    ) -> ApiResponseBoolean:
        """
        Parameters
        ----------
        name : str

        status : bool

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ApiResponseBoolean
            OK

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.plugin_manager_api.change_plugin_started_status(
            name="name",
            status=True,
        )
        """
        _response = self._raw_client.change_plugin_started_status(
            name=name, status=status, request_options=request_options
        )
        return _response.data

    def change_plugin_enabled_setting(
        self, *, name: str, status: bool, request_options: typing.Optional[RequestOptions] = None
    ) -> ApiResponseBoolean:
        """
        Parameters
        ----------
        name : str

        status : bool

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ApiResponseBoolean
            OK

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.plugin_manager_api.change_plugin_enabled_setting(
            name="name",
            status=True,
        )
        """
        _response = self._raw_client.change_plugin_enabled_setting(
            name=name, status=status, request_options=request_options
        )
        return _response.data

    def change_plugin_archive_setting(
        self, *, name: str, archive_enabled: bool, request_options: typing.Optional[RequestOptions] = None
    ) -> ApiResponseBoolean:
        """
        Parameters
        ----------
        name : str

        archive_enabled : bool

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ApiResponseBoolean
            OK

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.plugin_manager_api.change_plugin_archive_setting(
            name="name",
            archive_enabled=True,
        )
        """
        _response = self._raw_client.change_plugin_archive_setting(
            name=name, archive_enabled=archive_enabled, request_options=request_options
        )
        return _response.data

    def change_all_plugin_started_status(
        self, *, status: bool, request_options: typing.Optional[RequestOptions] = None
    ) -> ApiResponseBoolean:
        """
        Parameters
        ----------
        status : bool

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ApiResponseBoolean
            OK

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.plugin_manager_api.change_all_plugin_started_status(
            status=True,
        )
        """
        _response = self._raw_client.change_all_plugin_started_status(status=status, request_options=request_options)
        return _response.data

    def get_all_plugin_info(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> ApiResponseCollectionPluginInfo:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ApiResponseCollectionPluginInfo
            OK

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.plugin_manager_api.get_all_plugin_info()
        """
        _response = self._raw_client.get_all_plugin_info(request_options=request_options)
        return _response.data


class AsyncPluginManagerApiClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawPluginManagerApiClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawPluginManagerApiClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawPluginManagerApiClient
        """
        return self._raw_client

    async def change_plugin_started_status(
        self, *, name: str, status: bool, request_options: typing.Optional[RequestOptions] = None
    ) -> ApiResponseBoolean:
        """
        Parameters
        ----------
        name : str

        status : bool

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ApiResponseBoolean
            OK

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.plugin_manager_api.change_plugin_started_status(
                name="name",
                status=True,
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.change_plugin_started_status(
            name=name, status=status, request_options=request_options
        )
        return _response.data

    async def change_plugin_enabled_setting(
        self, *, name: str, status: bool, request_options: typing.Optional[RequestOptions] = None
    ) -> ApiResponseBoolean:
        """
        Parameters
        ----------
        name : str

        status : bool

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ApiResponseBoolean
            OK

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.plugin_manager_api.change_plugin_enabled_setting(
                name="name",
                status=True,
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.change_plugin_enabled_setting(
            name=name, status=status, request_options=request_options
        )
        return _response.data

    async def change_plugin_archive_setting(
        self, *, name: str, archive_enabled: bool, request_options: typing.Optional[RequestOptions] = None
    ) -> ApiResponseBoolean:
        """
        Parameters
        ----------
        name : str

        archive_enabled : bool

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ApiResponseBoolean
            OK

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.plugin_manager_api.change_plugin_archive_setting(
                name="name",
                archive_enabled=True,
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.change_plugin_archive_setting(
            name=name, archive_enabled=archive_enabled, request_options=request_options
        )
        return _response.data

    async def change_all_plugin_started_status(
        self, *, status: bool, request_options: typing.Optional[RequestOptions] = None
    ) -> ApiResponseBoolean:
        """
        Parameters
        ----------
        status : bool

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ApiResponseBoolean
            OK

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.plugin_manager_api.change_all_plugin_started_status(
                status=True,
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.change_all_plugin_started_status(
            status=status, request_options=request_options
        )
        return _response.data

    async def get_all_plugin_info(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> ApiResponseCollectionPluginInfo:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ApiResponseCollectionPluginInfo
            OK

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.plugin_manager_api.get_all_plugin_info()


        asyncio.run(main())
        """
        _response = await self._raw_client.get_all_plugin_info(request_options=request_options)
        return _response.data
