

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.plugin_chain_step import PluginChainStep
from ..types.plugin_render_status import PluginRenderStatus
from ..types.plugin_scan_result import PluginScanResult
from .raw_client import AsyncRawPluginsClient, RawPluginsClient
from .types.plugins_get_cached_response import PluginsGetCachedResponse
from .types.plugins_render_start_response import PluginsRenderStartResponse
from .types.plugins_status_response import PluginsStatusResponse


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

    def get_cached(self, *, request_options: typing.Optional[RequestOptions] = None) -> PluginsGetCachedResponse:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        PluginsGetCachedResponse
            Inventory, or null before the first scan

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
        )
        client.plugins.get_cached()
        """
        _response = self._raw_client.get_cached(request_options=request_options)
        return _response.data

    def scan(
        self,
        *,
        paths: typing.Optional[typing.Sequence[str]] = OMIT,
        stream: typing.Optional[bool] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> PluginScanResult:
        """
        Streams progress as SSE (events `progress`, `done`, `error`) unless `stream` is false.

        Parameters
        ----------
        paths : typing.Optional[typing.Sequence[str]]

        stream : typing.Optional[bool]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        PluginScanResult
            SSE progress or the scan result

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
        )
        client.plugins.scan()
        """
        _response = self._raw_client.scan(paths=paths, stream=stream, request_options=request_options)
        return _response.data

    def describe(
        self, *, path: str, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.Dict[str, typing.Any]:
        """
        Parameters
        ----------
        path : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.Dict[str, typing.Any]
            Plugin description

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
        )
        client.plugins.describe(
            path="path",
        )
        """
        _response = self._raw_client.describe(path=path, request_options=request_options)
        return _response.data

    def render_start(
        self,
        *,
        input: str,
        chain: typing.Sequence[PluginChainStep],
        request_options: typing.Optional[RequestOptions] = None,
    ) -> PluginsRenderStartResponse:
        """
        Parameters
        ----------
        input : str

        chain : typing.Sequence[PluginChainStep]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        PluginsRenderStartResponse
            Job queued

        Examples
        --------
        from fern import FernApi, PluginChainStep

        client = FernApi(
            api_key="YOUR_API_KEY",
        )
        client.plugins.render_start(
            input="input",
            chain=[
                PluginChainStep(
                    path="path",
                )
            ],
        )
        """
        _response = self._raw_client.render_start(input=input, chain=chain, request_options=request_options)
        return _response.data

    def render_get(self, id: str, *, request_options: typing.Optional[RequestOptions] = None) -> PluginRenderStatus:
        """
        Parameters
        ----------
        id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        PluginRenderStatus
            Job status

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
        )
        client.plugins.render_get(
            id="id",
        )
        """
        _response = self._raw_client.render_get(id, request_options=request_options)
        return _response.data

    def render_audio(
        self, id: str, *, range: typing.Optional[str] = None, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.Iterator[bytes]:
        """
        Parameters
        ----------
        id : str

        range : typing.Optional[str]
            HTTP byte range, e.g. `bytes=0-`.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration. You can pass in configuration such as `chunk_size`, and more to customize the request and response.

        Returns
        -------
        typing.Iterator[bytes]
            WAV audio (range-aware)

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
        )
        client.plugins.render_audio(
            id="id",
        )
        """
        with self._raw_client.render_audio(id, range=range, request_options=request_options) as r:
            yield from r.data

    def status(self, *, request_options: typing.Optional[RequestOptions] = None) -> PluginsStatusResponse:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        PluginsStatusResponse
            Snapshot

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
        )
        client.plugins.status()
        """
        _response = self._raw_client.status(request_options=request_options)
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

    async def get_cached(self, *, request_options: typing.Optional[RequestOptions] = None) -> PluginsGetCachedResponse:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        PluginsGetCachedResponse
            Inventory, or null before the first scan

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.plugins.get_cached()


        asyncio.run(main())
        """
        _response = await self._raw_client.get_cached(request_options=request_options)
        return _response.data

    async def scan(
        self,
        *,
        paths: typing.Optional[typing.Sequence[str]] = OMIT,
        stream: typing.Optional[bool] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> PluginScanResult:
        """
        Streams progress as SSE (events `progress`, `done`, `error`) unless `stream` is false.

        Parameters
        ----------
        paths : typing.Optional[typing.Sequence[str]]

        stream : typing.Optional[bool]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        PluginScanResult
            SSE progress or the scan result

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.plugins.scan()


        asyncio.run(main())
        """
        _response = await self._raw_client.scan(paths=paths, stream=stream, request_options=request_options)
        return _response.data

    async def describe(
        self, *, path: str, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.Dict[str, typing.Any]:
        """
        Parameters
        ----------
        path : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.Dict[str, typing.Any]
            Plugin description

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.plugins.describe(
                path="path",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.describe(path=path, request_options=request_options)
        return _response.data

    async def render_start(
        self,
        *,
        input: str,
        chain: typing.Sequence[PluginChainStep],
        request_options: typing.Optional[RequestOptions] = None,
    ) -> PluginsRenderStartResponse:
        """
        Parameters
        ----------
        input : str

        chain : typing.Sequence[PluginChainStep]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        PluginsRenderStartResponse
            Job queued

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi, PluginChainStep

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.plugins.render_start(
                input="input",
                chain=[
                    PluginChainStep(
                        path="path",
                    )
                ],
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.render_start(input=input, chain=chain, request_options=request_options)
        return _response.data

    async def render_get(
        self, id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> PluginRenderStatus:
        """
        Parameters
        ----------
        id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        PluginRenderStatus
            Job status

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.plugins.render_get(
                id="id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.render_get(id, request_options=request_options)
        return _response.data

    async def render_audio(
        self, id: str, *, range: typing.Optional[str] = None, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.AsyncIterator[bytes]:
        """
        Parameters
        ----------
        id : str

        range : typing.Optional[str]
            HTTP byte range, e.g. `bytes=0-`.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration. You can pass in configuration such as `chunk_size`, and more to customize the request and response.

        Returns
        -------
        typing.AsyncIterator[bytes]
            WAV audio (range-aware)

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.plugins.render_audio(
                id="id",
            )


        asyncio.run(main())
        """
        async with self._raw_client.render_audio(id, range=range, request_options=request_options) as r:
            async for _chunk in r.data:
                yield _chunk

    async def status(self, *, request_options: typing.Optional[RequestOptions] = None) -> PluginsStatusResponse:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        PluginsStatusResponse
            Snapshot

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.plugins.status()


        asyncio.run(main())
        """
        _response = await self._raw_client.status(request_options=request_options)
        return _response.data
