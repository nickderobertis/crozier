

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.vfs_handle import VfsHandle
from .raw_client import AsyncRawVirtualFilesystemServiceV1Client, RawVirtualFilesystemServiceV1Client


OMIT = typing.cast(typing.Any, ...)


class VirtualFilesystemServiceV1Client:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawVirtualFilesystemServiceV1Client(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawVirtualFilesystemServiceV1Client:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawVirtualFilesystemServiceV1Client
        """
        return self._raw_client

    def delete_vfs_url(
        self, *, vfs_url: typing.Optional[str] = None, request_options: typing.Optional[RequestOptions] = None
    ) -> None:
        """
        <b>Roles Required:</b> api-access,ict-administrator<br>

        Parameters
        ----------
        vfs_url : typing.Optional[str]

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
            base_url="https://yourhost.com/path/to/api",
        )
        client.virtual_filesystem_service_v1.delete_vfs_url()
        """
        _response = self._raw_client.delete_vfs_url(vfs_url=vfs_url, request_options=request_options)
        return _response.data

    def download_file_by_vfs_url(
        self, *, vfs_url: typing.Optional[str] = None, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.Iterator[bytes]:
        """
        <b>Roles Required:</b> api-access,ict-administrator<br>

        Parameters
        ----------
        vfs_url : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration. You can pass in configuration such as `chunk_size`, and more to customize the request and response.

        Returns
        -------
        typing.Iterator[bytes]
            OK

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.virtual_filesystem_service_v1.download_file_by_vfs_url()
        """
        with self._raw_client.download_file_by_vfs_url(vfs_url=vfs_url, request_options=request_options) as r:
            yield from r.data

    def list_vfs_url(
        self, *, vfs_url: typing.Optional[str] = None, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.List[VfsHandle]:
        """
        <b>Roles Required:</b> api-access,ict-administrator<br>

        Parameters
        ----------
        vfs_url : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[VfsHandle]
            OK

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.virtual_filesystem_service_v1.list_vfs_url()
        """
        _response = self._raw_client.list_vfs_url(vfs_url=vfs_url, request_options=request_options)
        return _response.data

    def mkdirs_vfs_url(
        self, *, vfs_url: typing.Optional[str] = None, request_options: typing.Optional[RequestOptions] = None
    ) -> None:
        """
        <b>Roles Required:</b> api-access,ict-administrator<br>

        Parameters
        ----------
        vfs_url : typing.Optional[str]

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
            base_url="https://yourhost.com/path/to/api",
        )
        client.virtual_filesystem_service_v1.mkdirs_vfs_url()
        """
        _response = self._raw_client.mkdirs_vfs_url(vfs_url=vfs_url, request_options=request_options)
        return _response.data

    def upload_file_to_vfs_url(
        self,
        *,
        request: typing.Union[bytes, typing.Iterator[bytes], typing.AsyncIterator[bytes]],
        vfs_url: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        <b>Roles Required:</b> api-access,ict-administrator<br>

        Parameters
        ----------
        request : typing.Union[bytes, typing.Iterator[bytes], typing.AsyncIterator[bytes]]

        vfs_url : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None
        """
        _response = self._raw_client.upload_file_to_vfs_url(
            request=request, vfs_url=vfs_url, request_options=request_options
        )
        return _response.data


class AsyncVirtualFilesystemServiceV1Client:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawVirtualFilesystemServiceV1Client(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawVirtualFilesystemServiceV1Client:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawVirtualFilesystemServiceV1Client
        """
        return self._raw_client

    async def delete_vfs_url(
        self, *, vfs_url: typing.Optional[str] = None, request_options: typing.Optional[RequestOptions] = None
    ) -> None:
        """
        <b>Roles Required:</b> api-access,ict-administrator<br>

        Parameters
        ----------
        vfs_url : typing.Optional[str]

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
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.virtual_filesystem_service_v1.delete_vfs_url()


        asyncio.run(main())
        """
        _response = await self._raw_client.delete_vfs_url(vfs_url=vfs_url, request_options=request_options)
        return _response.data

    async def download_file_by_vfs_url(
        self, *, vfs_url: typing.Optional[str] = None, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.AsyncIterator[bytes]:
        """
        <b>Roles Required:</b> api-access,ict-administrator<br>

        Parameters
        ----------
        vfs_url : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration. You can pass in configuration such as `chunk_size`, and more to customize the request and response.

        Returns
        -------
        typing.AsyncIterator[bytes]
            OK

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.virtual_filesystem_service_v1.download_file_by_vfs_url()


        asyncio.run(main())
        """
        async with self._raw_client.download_file_by_vfs_url(vfs_url=vfs_url, request_options=request_options) as r:
            async for _chunk in r.data:
                yield _chunk

    async def list_vfs_url(
        self, *, vfs_url: typing.Optional[str] = None, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.List[VfsHandle]:
        """
        <b>Roles Required:</b> api-access,ict-administrator<br>

        Parameters
        ----------
        vfs_url : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[VfsHandle]
            OK

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.virtual_filesystem_service_v1.list_vfs_url()


        asyncio.run(main())
        """
        _response = await self._raw_client.list_vfs_url(vfs_url=vfs_url, request_options=request_options)
        return _response.data

    async def mkdirs_vfs_url(
        self, *, vfs_url: typing.Optional[str] = None, request_options: typing.Optional[RequestOptions] = None
    ) -> None:
        """
        <b>Roles Required:</b> api-access,ict-administrator<br>

        Parameters
        ----------
        vfs_url : typing.Optional[str]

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
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.virtual_filesystem_service_v1.mkdirs_vfs_url()


        asyncio.run(main())
        """
        _response = await self._raw_client.mkdirs_vfs_url(vfs_url=vfs_url, request_options=request_options)
        return _response.data

    async def upload_file_to_vfs_url(
        self,
        *,
        request: typing.Union[bytes, typing.Iterator[bytes], typing.AsyncIterator[bytes]],
        vfs_url: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        <b>Roles Required:</b> api-access,ict-administrator<br>

        Parameters
        ----------
        request : typing.Union[bytes, typing.Iterator[bytes], typing.AsyncIterator[bytes]]

        vfs_url : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None
        """
        _response = await self._raw_client.upload_file_to_vfs_url(
            request=request, vfs_url=vfs_url, request_options=request_options
        )
        return _response.data
