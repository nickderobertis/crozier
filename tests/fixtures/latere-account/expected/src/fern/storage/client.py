

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.reserved_folders import ReservedFolders
from .raw_client import AsyncRawStorageClient, RawStorageClient


class StorageClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawStorageClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawStorageClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawStorageClient
        """
        return self._raw_client

    def read_reserved_folders(self, *, request_options: typing.Optional[RequestOptions] = None) -> ReservedFolders:
        """
        The folders the platform keeps at the top of every space of Storage, in the order a client shows them. Each is the folder `files/<name>` of a space, with `name` compared without regard to the case of its letters. Anyone who reads the space opens, downloads and shares what is inside one, and nobody renames, writes or deletes there: Storage refuses such a change with `403` and the reason `reserved_folder` in the detail of its answer. `children` says what a folder directly inside is named after: `session` for a conversation's id, `project` for a project's, and `scope` for memory, whose folders are `you` and `projects`. `readers` says who reads inside one of those: `space` for everyone who reads the rest of the space, and `session` for the people who read that conversation, its starter and the owners and admins of the organization it runs in. A member of an organization who is neither is never listed a `session` folder by Storage, so a client shows them the conversations they read and opens each folder by its own path. `versions` and `trash` say whether a file inside keeps earlier versions and whether a delete inside can be undone. The answer names no space and no person and is the same for every caller. Any token for the audience reads it, a key narrowed to Storage included.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ReservedFolders
            The reserved folders.

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.storage.read_reserved_folders()
        """
        _response = self._raw_client.read_reserved_folders(request_options=request_options)
        return _response.data


class AsyncStorageClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawStorageClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawStorageClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawStorageClient
        """
        return self._raw_client

    async def read_reserved_folders(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> ReservedFolders:
        """
        The folders the platform keeps at the top of every space of Storage, in the order a client shows them. Each is the folder `files/<name>` of a space, with `name` compared without regard to the case of its letters. Anyone who reads the space opens, downloads and shares what is inside one, and nobody renames, writes or deletes there: Storage refuses such a change with `403` and the reason `reserved_folder` in the detail of its answer. `children` says what a folder directly inside is named after: `session` for a conversation's id, `project` for a project's, and `scope` for memory, whose folders are `you` and `projects`. `readers` says who reads inside one of those: `space` for everyone who reads the rest of the space, and `session` for the people who read that conversation, its starter and the owners and admins of the organization it runs in. A member of an organization who is neither is never listed a `session` folder by Storage, so a client shows them the conversations they read and opens each folder by its own path. `versions` and `trash` say whether a file inside keeps earlier versions and whether a delete inside can be undone. The answer names no space and no person and is the same for every caller. Any token for the audience reads it, a key narrowed to Storage included.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ReservedFolders
            The reserved folders.

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.storage.read_reserved_folders()


        asyncio.run(main())
        """
        _response = await self._raw_client.read_reserved_folders(request_options=request_options)
        return _response.data
