

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.note import Note
from ..types.success import Success
from ..types.sync_change import SyncChange
from .raw_client import AsyncRawSyncClient, RawSyncClient


OMIT = typing.cast(typing.Any, ...)


class SyncClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawSyncClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawSyncClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawSyncClient
        """
        return self._raw_client

    def pull_changes_since_timestamp(
        self, *, since: int, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.List[Note]:
        """
        Parameters
        ----------
        since : int
            Unix timestamp in milliseconds

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[Note]
            Notes updated since the given timestamp

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.sync.pull_changes_since_timestamp(
            since=1,
        )
        """
        _response = self._raw_client.pull_changes_since_timestamp(since=since, request_options=request_options)
        return _response.data

    def push_local_changes(
        self, *, changes: typing.Sequence[SyncChange], request_options: typing.Optional[RequestOptions] = None
    ) -> Success:
        """
        Parameters
        ----------
        changes : typing.Sequence[SyncChange]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Success
            Changes applied

        Examples
        --------
        from fern import FernApi, SyncChange, SyncChangeOperation

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.sync.push_local_changes(
            changes=[
                SyncChange(
                    note_id="noteId",
                    operation=SyncChangeOperation.CREATE,
                    timestamp=1,
                )
            ],
        )
        """
        _response = self._raw_client.push_local_changes(changes=changes, request_options=request_options)
        return _response.data


class AsyncSyncClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawSyncClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawSyncClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawSyncClient
        """
        return self._raw_client

    async def pull_changes_since_timestamp(
        self, *, since: int, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.List[Note]:
        """
        Parameters
        ----------
        since : int
            Unix timestamp in milliseconds

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[Note]
            Notes updated since the given timestamp

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.sync.pull_changes_since_timestamp(
                since=1,
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.pull_changes_since_timestamp(since=since, request_options=request_options)
        return _response.data

    async def push_local_changes(
        self, *, changes: typing.Sequence[SyncChange], request_options: typing.Optional[RequestOptions] = None
    ) -> Success:
        """
        Parameters
        ----------
        changes : typing.Sequence[SyncChange]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Success
            Changes applied

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi, SyncChange, SyncChangeOperation

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.sync.push_local_changes(
                changes=[
                    SyncChange(
                        note_id="noteId",
                        operation=SyncChangeOperation.CREATE,
                        timestamp=1,
                    )
                ],
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.push_local_changes(changes=changes, request_options=request_options)
        return _response.data
