

import typing

from .. import core
from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.plugin_info import PluginInfo
from ..types.plugin_list import PluginList
from ..types.plugin_manifest import PluginManifest
from ..types.plugin_success import PluginSuccess
from ..types.reload_plugins_result import ReloadPluginsResult
from .raw_client import AsyncRawPluginsClient, RawPluginsClient


OMIT = typing.cast(typing.Any, ...)


class PluginsClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawPluginsClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawPluginsClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawPluginsClient
        """
        return self._raw_client

    def get_plugins(self, *, request_options: typing.Optional[RequestOptions] = None) -> PluginList:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        PluginList
            Installed plugins

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            webhook_secret="YOUR_WEBHOOK_SECRET",
            token="YOUR_TOKEN",
        )
        client.plugins.get_plugins()
        """
        _response = self._raw_client.get_plugins(request_options=request_options)
        return _response.data

    def post_plugins(
        self,
        *,
        path: typing.Optional[str] = OMIT,
        url: typing.Optional[str] = OMIT,
        subdirectory: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> PluginInfo:
        """
        Parameters
        ----------
        path : typing.Optional[str]

        url : typing.Optional[str]

        subdirectory : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        PluginInfo
            Installed plugin

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            webhook_secret="YOUR_WEBHOOK_SECRET",
            token="YOUR_TOKEN",
        )
        client.plugins.post_plugins()
        """
        _response = self._raw_client.post_plugins(
            path=path, url=url, subdirectory=subdirectory, request_options=request_options
        )
        return _response.data

    def get_plugins_by_id_manifest(
        self, id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> PluginManifest:
        """
        Parameters
        ----------
        id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        PluginManifest
            Plugin manifest

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            webhook_secret="YOUR_WEBHOOK_SECRET",
            token="YOUR_TOKEN",
        )
        client.plugins.get_plugins_by_id_manifest(
            id="id",
        )
        """
        _response = self._raw_client.get_plugins_by_id_manifest(id, request_options=request_options)
        return _response.data

    def post_plugins_upload(
        self,
        *,
        file: core.File,
        subdirectory: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> PluginInfo:
        """
        Parameters
        ----------
        file : core.File
            See core.File for more documentation

        subdirectory : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        PluginInfo
            Installed plugin

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            webhook_secret="YOUR_WEBHOOK_SECRET",
            token="YOUR_TOKEN",
        )
        client.plugins.post_plugins_upload()
        """
        _response = self._raw_client.post_plugins_upload(
            file=file, subdirectory=subdirectory, request_options=request_options
        )
        return _response.data

    def delete_plugins_by_id(
        self,
        id: str,
        *,
        delete_files: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> PluginSuccess:
        """
        Parameters
        ----------
        id : str

        delete_files : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        PluginSuccess
            Plugin removed

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            webhook_secret="YOUR_WEBHOOK_SECRET",
            token="YOUR_TOKEN",
        )
        client.plugins.delete_plugins_by_id(
            id="id",
        )
        """
        _response = self._raw_client.delete_plugins_by_id(
            id, delete_files=delete_files, request_options=request_options
        )
        return _response.data

    def patch_plugins_by_id(
        self, id: str, *, enabled: bool, request_options: typing.Optional[RequestOptions] = None
    ) -> PluginSuccess:
        """
        Parameters
        ----------
        id : str

        enabled : bool

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        PluginSuccess
            Plugin state updated

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            webhook_secret="YOUR_WEBHOOK_SECRET",
            token="YOUR_TOKEN",
        )
        client.plugins.patch_plugins_by_id(
            id="id",
            enabled=True,
        )
        """
        _response = self._raw_client.patch_plugins_by_id(id, enabled=enabled, request_options=request_options)
        return _response.data

    def post_plugins_reload(self, *, request_options: typing.Optional[RequestOptions] = None) -> ReloadPluginsResult:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ReloadPluginsResult
            Reload result

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            webhook_secret="YOUR_WEBHOOK_SECRET",
            token="YOUR_TOKEN",
        )
        client.plugins.post_plugins_reload()
        """
        _response = self._raw_client.post_plugins_reload(request_options=request_options)
        return _response.data


class AsyncPluginsClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawPluginsClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawPluginsClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawPluginsClient
        """
        return self._raw_client

    async def get_plugins(self, *, request_options: typing.Optional[RequestOptions] = None) -> PluginList:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        PluginList
            Installed plugins

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            webhook_secret="YOUR_WEBHOOK_SECRET",
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.plugins.get_plugins()


        asyncio.run(main())
        """
        _response = await self._raw_client.get_plugins(request_options=request_options)
        return _response.data

    async def post_plugins(
        self,
        *,
        path: typing.Optional[str] = OMIT,
        url: typing.Optional[str] = OMIT,
        subdirectory: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> PluginInfo:
        """
        Parameters
        ----------
        path : typing.Optional[str]

        url : typing.Optional[str]

        subdirectory : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        PluginInfo
            Installed plugin

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            webhook_secret="YOUR_WEBHOOK_SECRET",
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.plugins.post_plugins()


        asyncio.run(main())
        """
        _response = await self._raw_client.post_plugins(
            path=path, url=url, subdirectory=subdirectory, request_options=request_options
        )
        return _response.data

    async def get_plugins_by_id_manifest(
        self, id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> PluginManifest:
        """
        Parameters
        ----------
        id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        PluginManifest
            Plugin manifest

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            webhook_secret="YOUR_WEBHOOK_SECRET",
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.plugins.get_plugins_by_id_manifest(
                id="id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_plugins_by_id_manifest(id, request_options=request_options)
        return _response.data

    async def post_plugins_upload(
        self,
        *,
        file: core.File,
        subdirectory: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> PluginInfo:
        """
        Parameters
        ----------
        file : core.File
            See core.File for more documentation

        subdirectory : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        PluginInfo
            Installed plugin

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            webhook_secret="YOUR_WEBHOOK_SECRET",
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.plugins.post_plugins_upload()


        asyncio.run(main())
        """
        _response = await self._raw_client.post_plugins_upload(
            file=file, subdirectory=subdirectory, request_options=request_options
        )
        return _response.data

    async def delete_plugins_by_id(
        self,
        id: str,
        *,
        delete_files: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> PluginSuccess:
        """
        Parameters
        ----------
        id : str

        delete_files : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        PluginSuccess
            Plugin removed

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            webhook_secret="YOUR_WEBHOOK_SECRET",
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.plugins.delete_plugins_by_id(
                id="id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.delete_plugins_by_id(
            id, delete_files=delete_files, request_options=request_options
        )
        return _response.data

    async def patch_plugins_by_id(
        self, id: str, *, enabled: bool, request_options: typing.Optional[RequestOptions] = None
    ) -> PluginSuccess:
        """
        Parameters
        ----------
        id : str

        enabled : bool

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        PluginSuccess
            Plugin state updated

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            webhook_secret="YOUR_WEBHOOK_SECRET",
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.plugins.patch_plugins_by_id(
                id="id",
                enabled=True,
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.patch_plugins_by_id(id, enabled=enabled, request_options=request_options)
        return _response.data

    async def post_plugins_reload(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> ReloadPluginsResult:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ReloadPluginsResult
            Reload result

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            webhook_secret="YOUR_WEBHOOK_SECRET",
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.plugins.post_plugins_reload()


        asyncio.run(main())
        """
        _response = await self._raw_client.post_plugins_reload(request_options=request_options)
        return _response.data
