

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.sync_change import SyncChange
from .raw_client import AsyncRawSyncClient, RawSyncClient
from .types.sync_push_response import SyncPushResponse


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

    def push(
        self, *, changes: typing.Sequence[SyncChange], request_options: typing.Optional[RequestOptions] = None
    ) -> SyncPushResponse:
        """
        Changes are enqueued to the local sync queue and applied asynchronously.

        Parameters
        ----------
        changes : typing.Sequence[SyncChange]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        SyncPushResponse
            Result

        Examples
        --------
        import datetime

        from fern import FernApi, SyncChange, SyncChangeEntity, SyncChangeOp

        client = FernApi(
            api_key="YOUR_API_KEY",
        )
        client.sync.push(
            changes=[
                SyncChange(
                    entity=SyncChangeEntity.TRACKS,
                    entity_id="entityId",
                    op=SyncChangeOp.UPSERT,
                    updated_at=datetime.datetime.fromisoformat(
                        "2024-01-15 09:30:00+00:00",
                    ),
                )
            ],
        )
        """
        _response = self._raw_client.push(changes=changes, request_options=request_options)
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

    async def push(
        self, *, changes: typing.Sequence[SyncChange], request_options: typing.Optional[RequestOptions] = None
    ) -> SyncPushResponse:
        """
        Changes are enqueued to the local sync queue and applied asynchronously.

        Parameters
        ----------
        changes : typing.Sequence[SyncChange]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        SyncPushResponse
            Result

        Examples
        --------
        import asyncio
        import datetime

        from fern import AsyncFernApi, SyncChange, SyncChangeEntity, SyncChangeOp

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.sync.push(
                changes=[
                    SyncChange(
                        entity=SyncChangeEntity.TRACKS,
                        entity_id="entityId",
                        op=SyncChangeOp.UPSERT,
                        updated_at=datetime.datetime.fromisoformat(
                            "2024-01-15 09:30:00+00:00",
                        ),
                    )
                ],
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.push(changes=changes, request_options=request_options)
        return _response.data
