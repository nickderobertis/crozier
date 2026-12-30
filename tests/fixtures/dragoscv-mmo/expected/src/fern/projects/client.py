

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.project_asset import ProjectAsset
from .raw_client import AsyncRawProjectsClient, RawProjectsClient


OMIT = typing.cast(typing.Any, ...)


class ProjectsClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawProjectsClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawProjectsClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawProjectsClient
        """
        return self._raw_client

    def upload_asset(
        self,
        *,
        sha256: str,
        name: str,
        bytes: str,
        mime_type: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> ProjectAsset:
        """
        Parameters
        ----------
        sha256 : str

        name : str

        bytes : str

        mime_type : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ProjectAsset
            Stored asset

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
        )
        client.projects.upload_asset(
            sha256="sha256",
            name="name",
            bytes="bytes",
        )
        """
        _response = self._raw_client.upload_asset(
            sha256=sha256, name=name, bytes=bytes, mime_type=mime_type, request_options=request_options
        )
        return _response.data

    def get_asset(
        self, sha256: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.Iterator[bytes]:
        """
        Parameters
        ----------
        sha256 : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration. You can pass in configuration such as `chunk_size`, and more to customize the request and response.

        Returns
        -------
        typing.Iterator[bytes]
            Blob

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
        )
        client.projects.get_asset(
            sha256="sha256",
        )
        """
        with self._raw_client.get_asset(sha256, request_options=request_options) as r:
            yield from r.data

    def register_local_asset(
        self,
        *,
        source_path: str,
        sha256: typing.Optional[str] = OMIT,
        name: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> ProjectAsset:
        """
        Parameters
        ----------
        source_path : str

        sha256 : typing.Optional[str]

        name : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ProjectAsset
            Registered asset

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
        )
        client.projects.register_local_asset(
            source_path="sourcePath",
        )
        """
        _response = self._raw_client.register_local_asset(
            source_path=source_path, sha256=sha256, name=name, request_options=request_options
        )
        return _response.data


class AsyncProjectsClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawProjectsClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawProjectsClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawProjectsClient
        """
        return self._raw_client

    async def upload_asset(
        self,
        *,
        sha256: str,
        name: str,
        bytes: str,
        mime_type: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> ProjectAsset:
        """
        Parameters
        ----------
        sha256 : str

        name : str

        bytes : str

        mime_type : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ProjectAsset
            Stored asset

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.projects.upload_asset(
                sha256="sha256",
                name="name",
                bytes="bytes",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.upload_asset(
            sha256=sha256, name=name, bytes=bytes, mime_type=mime_type, request_options=request_options
        )
        return _response.data

    async def get_asset(
        self, sha256: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.AsyncIterator[bytes]:
        """
        Parameters
        ----------
        sha256 : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration. You can pass in configuration such as `chunk_size`, and more to customize the request and response.

        Returns
        -------
        typing.AsyncIterator[bytes]
            Blob

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.projects.get_asset(
                sha256="sha256",
            )


        asyncio.run(main())
        """
        async with self._raw_client.get_asset(sha256, request_options=request_options) as r:
            async for _chunk in r.data:
                yield _chunk

    async def register_local_asset(
        self,
        *,
        source_path: str,
        sha256: typing.Optional[str] = OMIT,
        name: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> ProjectAsset:
        """
        Parameters
        ----------
        source_path : str

        sha256 : typing.Optional[str]

        name : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ProjectAsset
            Registered asset

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.projects.register_local_asset(
                source_path="sourcePath",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.register_local_asset(
            source_path=source_path, sha256=sha256, name=name, request_options=request_options
        )
        return _response.data
