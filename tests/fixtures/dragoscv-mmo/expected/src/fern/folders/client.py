

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.folder_kind import FolderKind
from .raw_client import AsyncRawFoldersClient, RawFoldersClient
from .types.get_watch_events_response import GetWatchEventsResponse
from .types.list_folders_response import ListFoldersResponse
from .types.pick_folder_response import PickFolderResponse
from .types.remove_folder_response import RemoveFolderResponse
from .types.set_folder_kind_response import SetFolderKindResponse
from .types.set_folder_watch_response import SetFolderWatchResponse


OMIT = typing.cast(typing.Any, ...)


class FoldersClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawFoldersClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawFoldersClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawFoldersClient
        """
        return self._raw_client

    def list_folders(self, *, request_options: typing.Optional[RequestOptions] = None) -> ListFoldersResponse:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ListFoldersResponse
            Folders

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
        )
        client.folders.list_folders()
        """
        _response = self._raw_client.list_folders(request_options=request_options)
        return _response.data

    def pick_folder(
        self, *, kind: typing.Optional[FolderKind] = OMIT, request_options: typing.Optional[RequestOptions] = None
    ) -> PickFolderResponse:
        """
        Parameters
        ----------
        kind : typing.Optional[FolderKind]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        PickFolderResponse
            Picker result

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
        )
        client.folders.pick_folder()
        """
        _response = self._raw_client.pick_folder(kind=kind, request_options=request_options)
        return _response.data

    def remove_folder(
        self, *, path: typing.Optional[str] = OMIT, request_options: typing.Optional[RequestOptions] = None
    ) -> RemoveFolderResponse:
        """
        Parameters
        ----------
        path : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        RemoveFolderResponse
            Removed

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
        )
        client.folders.remove_folder()
        """
        _response = self._raw_client.remove_folder(path=path, request_options=request_options)
        return _response.data

    def set_folder_watch(
        self, *, path: str, watch: typing.Optional[bool] = OMIT, request_options: typing.Optional[RequestOptions] = None
    ) -> SetFolderWatchResponse:
        """
        Parameters
        ----------
        path : str

        watch : typing.Optional[bool]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        SetFolderWatchResponse
            Watcher state

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
        )
        client.folders.set_folder_watch(
            path="path",
        )
        """
        _response = self._raw_client.set_folder_watch(path=path, watch=watch, request_options=request_options)
        return _response.data

    def set_folder_kind(
        self, *, path: str, kind: FolderKind, request_options: typing.Optional[RequestOptions] = None
    ) -> SetFolderKindResponse:
        """
        Parameters
        ----------
        path : str

        kind : FolderKind

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        SetFolderKindResponse
            Updated

        Examples
        --------
        from fern import FernApi, FolderKind

        client = FernApi(
            api_key="YOUR_API_KEY",
        )
        client.folders.set_folder_kind(
            path="path",
            kind=FolderKind.MUSIC,
        )
        """
        _response = self._raw_client.set_folder_kind(path=path, kind=kind, request_options=request_options)
        return _response.data

    def get_watch_events(
        self, *, since: typing.Optional[int] = None, request_options: typing.Optional[RequestOptions] = None
    ) -> GetWatchEventsResponse:
        """
        Plain JSON long-poll, not SSE.

        Parameters
        ----------
        since : typing.Optional[int]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        GetWatchEventsResponse
            Events

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
        )
        client.folders.get_watch_events()
        """
        _response = self._raw_client.get_watch_events(since=since, request_options=request_options)
        return _response.data


class AsyncFoldersClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawFoldersClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawFoldersClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawFoldersClient
        """
        return self._raw_client

    async def list_folders(self, *, request_options: typing.Optional[RequestOptions] = None) -> ListFoldersResponse:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ListFoldersResponse
            Folders

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.folders.list_folders()


        asyncio.run(main())
        """
        _response = await self._raw_client.list_folders(request_options=request_options)
        return _response.data

    async def pick_folder(
        self, *, kind: typing.Optional[FolderKind] = OMIT, request_options: typing.Optional[RequestOptions] = None
    ) -> PickFolderResponse:
        """
        Parameters
        ----------
        kind : typing.Optional[FolderKind]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        PickFolderResponse
            Picker result

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.folders.pick_folder()


        asyncio.run(main())
        """
        _response = await self._raw_client.pick_folder(kind=kind, request_options=request_options)
        return _response.data

    async def remove_folder(
        self, *, path: typing.Optional[str] = OMIT, request_options: typing.Optional[RequestOptions] = None
    ) -> RemoveFolderResponse:
        """
        Parameters
        ----------
        path : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        RemoveFolderResponse
            Removed

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.folders.remove_folder()


        asyncio.run(main())
        """
        _response = await self._raw_client.remove_folder(path=path, request_options=request_options)
        return _response.data

    async def set_folder_watch(
        self, *, path: str, watch: typing.Optional[bool] = OMIT, request_options: typing.Optional[RequestOptions] = None
    ) -> SetFolderWatchResponse:
        """
        Parameters
        ----------
        path : str

        watch : typing.Optional[bool]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        SetFolderWatchResponse
            Watcher state

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.folders.set_folder_watch(
                path="path",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.set_folder_watch(path=path, watch=watch, request_options=request_options)
        return _response.data

    async def set_folder_kind(
        self, *, path: str, kind: FolderKind, request_options: typing.Optional[RequestOptions] = None
    ) -> SetFolderKindResponse:
        """
        Parameters
        ----------
        path : str

        kind : FolderKind

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        SetFolderKindResponse
            Updated

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi, FolderKind

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.folders.set_folder_kind(
                path="path",
                kind=FolderKind.MUSIC,
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.set_folder_kind(path=path, kind=kind, request_options=request_options)
        return _response.data

    async def get_watch_events(
        self, *, since: typing.Optional[int] = None, request_options: typing.Optional[RequestOptions] = None
    ) -> GetWatchEventsResponse:
        """
        Plain JSON long-poll, not SSE.

        Parameters
        ----------
        since : typing.Optional[int]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        GetWatchEventsResponse
            Events

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.folders.get_watch_events()


        asyncio.run(main())
        """
        _response = await self._raw_client.get_watch_events(since=since, request_options=request_options)
        return _response.data
