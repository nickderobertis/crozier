

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.ok import Ok
from ..types.render_job import RenderJob
from .raw_client import AsyncRawRenderClient, RawRenderClient
from .types.render_list_response import RenderListResponse
from .types.render_start_request_format import RenderStartRequestFormat
from .types.render_start_request_mode import RenderStartRequestMode
from .types.render_start_response import RenderStartResponse
from .types.render_upload_response import RenderUploadResponse


OMIT = typing.cast(typing.Any, ...)


class RenderClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawRenderClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawRenderClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawRenderClient
        """
        return self._raw_client

    def start(
        self,
        *,
        project_external_id: str,
        format: typing.Optional[RenderStartRequestFormat] = OMIT,
        mode: typing.Optional[RenderStartRequestMode] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> RenderStartResponse:
        """
        Parameters
        ----------
        project_external_id : str

        format : typing.Optional[RenderStartRequestFormat]

        mode : typing.Optional[RenderStartRequestMode]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        RenderStartResponse
            Job created

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
        )
        client.render.start(
            project_external_id="projectExternalId",
        )
        """
        _response = self._raw_client.start(
            project_external_id=project_external_id, format=format, mode=mode, request_options=request_options
        )
        return _response.data

    def list(self, *, request_options: typing.Optional[RequestOptions] = None) -> RenderListResponse:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        RenderListResponse
            Jobs

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
        )
        client.render.list()
        """
        _response = self._raw_client.list(request_options=request_options)
        return _response.data

    def get(self, id: str, *, request_options: typing.Optional[RequestOptions] = None) -> RenderJob:
        """
        Parameters
        ----------
        id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        RenderJob
            Job

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
        )
        client.render.get(
            id="id",
        )
        """
        _response = self._raw_client.get(id, request_options=request_options)
        return _response.data

    def delete(self, id: str, *, request_options: typing.Optional[RequestOptions] = None) -> Ok:
        """
        Parameters
        ----------
        id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Ok
            Removed

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
        )
        client.render.delete(
            id="id",
        )
        """
        _response = self._raw_client.delete(id, request_options=request_options)
        return _response.data

    def upload(
        self, id: str, *, request: bytes, request_options: typing.Optional[RequestOptions] = None
    ) -> RenderUploadResponse:
        """
        Parameters
        ----------
        id : str

        request : bytes

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        RenderUploadResponse
            Upload result

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
        )
        client.render.upload(
            id="id",
            request="string",
        )
        """
        _response = self._raw_client.upload(id, request=request, request_options=request_options)
        return _response.data

    def download(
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
            Audio

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
        )
        client.render.download(
            id="id",
        )
        """
        with self._raw_client.download(id, range=range, request_options=request_options) as r:
            yield from r.data


class AsyncRenderClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawRenderClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawRenderClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawRenderClient
        """
        return self._raw_client

    async def start(
        self,
        *,
        project_external_id: str,
        format: typing.Optional[RenderStartRequestFormat] = OMIT,
        mode: typing.Optional[RenderStartRequestMode] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> RenderStartResponse:
        """
        Parameters
        ----------
        project_external_id : str

        format : typing.Optional[RenderStartRequestFormat]

        mode : typing.Optional[RenderStartRequestMode]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        RenderStartResponse
            Job created

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.render.start(
                project_external_id="projectExternalId",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.start(
            project_external_id=project_external_id, format=format, mode=mode, request_options=request_options
        )
        return _response.data

    async def list(self, *, request_options: typing.Optional[RequestOptions] = None) -> RenderListResponse:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        RenderListResponse
            Jobs

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.render.list()


        asyncio.run(main())
        """
        _response = await self._raw_client.list(request_options=request_options)
        return _response.data

    async def get(self, id: str, *, request_options: typing.Optional[RequestOptions] = None) -> RenderJob:
        """
        Parameters
        ----------
        id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        RenderJob
            Job

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.render.get(
                id="id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get(id, request_options=request_options)
        return _response.data

    async def delete(self, id: str, *, request_options: typing.Optional[RequestOptions] = None) -> Ok:
        """
        Parameters
        ----------
        id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Ok
            Removed

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.render.delete(
                id="id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.delete(id, request_options=request_options)
        return _response.data

    async def upload(
        self, id: str, *, request: bytes, request_options: typing.Optional[RequestOptions] = None
    ) -> RenderUploadResponse:
        """
        Parameters
        ----------
        id : str

        request : bytes

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        RenderUploadResponse
            Upload result

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.render.upload(
                id="id",
                request="string",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.upload(id, request=request, request_options=request_options)
        return _response.data

    async def download(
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
            Audio

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.render.download(
                id="id",
            )


        asyncio.run(main())
        """
        async with self._raw_client.download(id, range=range, request_options=request_options) as r:
            async for _chunk in r.data:
                yield _chunk
