

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.folder_kind import FolderKind
from ..types.fs_listing import FsListing
from .raw_client import AsyncRawFsClient, RawFsClient
from .types.add_folder_by_path_response import AddFolderByPathResponse
from .types.list_drives_response import ListDrivesResponse


OMIT = typing.cast(typing.Any, ...)


class FsClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawFsClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawFsClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawFsClient
        """
        return self._raw_client

    def list_drives(self, *, request_options: typing.Optional[RequestOptions] = None) -> ListDrivesResponse:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ListDrivesResponse
            Drives

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
        )
        client.fs.list_drives()
        """
        _response = self._raw_client.list_drives(request_options=request_options)
        return _response.data

    def list_directory(self, *, path: str, request_options: typing.Optional[RequestOptions] = None) -> FsListing:
        """
        Parameters
        ----------
        path : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        FsListing
            Listing

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
        )
        client.fs.list_directory(
            path="path",
        )
        """
        _response = self._raw_client.list_directory(path=path, request_options=request_options)
        return _response.data

    def add_folder_by_path(
        self,
        *,
        path: str,
        kind: typing.Optional[FolderKind] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AddFolderByPathResponse:
        """
        Parameters
        ----------
        path : str

        kind : typing.Optional[FolderKind]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AddFolderByPathResponse
            Added

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
        )
        client.fs.add_folder_by_path(
            path="path",
        )
        """
        _response = self._raw_client.add_folder_by_path(path=path, kind=kind, request_options=request_options)
        return _response.data

    def check_files(
        self, *, paths: typing.Sequence[str], request_options: typing.Optional[RequestOptions] = None
    ) -> typing.Dict[str, bool]:
        """
        Parameters
        ----------
        paths : typing.Sequence[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.Dict[str, bool]
            Map of path to existence

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
        )
        client.fs.check_files(
            paths=["paths"],
        )
        """
        _response = self._raw_client.check_files(paths=paths, request_options=request_options)
        return _response.data


class AsyncFsClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawFsClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawFsClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawFsClient
        """
        return self._raw_client

    async def list_drives(self, *, request_options: typing.Optional[RequestOptions] = None) -> ListDrivesResponse:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ListDrivesResponse
            Drives

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.fs.list_drives()


        asyncio.run(main())
        """
        _response = await self._raw_client.list_drives(request_options=request_options)
        return _response.data

    async def list_directory(self, *, path: str, request_options: typing.Optional[RequestOptions] = None) -> FsListing:
        """
        Parameters
        ----------
        path : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        FsListing
            Listing

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.fs.list_directory(
                path="path",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.list_directory(path=path, request_options=request_options)
        return _response.data

    async def add_folder_by_path(
        self,
        *,
        path: str,
        kind: typing.Optional[FolderKind] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AddFolderByPathResponse:
        """
        Parameters
        ----------
        path : str

        kind : typing.Optional[FolderKind]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AddFolderByPathResponse
            Added

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.fs.add_folder_by_path(
                path="path",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.add_folder_by_path(path=path, kind=kind, request_options=request_options)
        return _response.data

    async def check_files(
        self, *, paths: typing.Sequence[str], request_options: typing.Optional[RequestOptions] = None
    ) -> typing.Dict[str, bool]:
        """
        Parameters
        ----------
        paths : typing.Sequence[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.Dict[str, bool]
            Map of path to existence

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.fs.check_files(
                paths=["paths"],
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.check_files(paths=paths, request_options=request_options)
        return _response.data
