

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.sync_ack_dto import SyncAckDto
from ..types.sync_entity_type import SyncEntityType
from ..types.sync_request_type import SyncRequestType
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

    def get_sync_ack(self, *, request_options: typing.Optional[RequestOptions] = None) -> typing.List[SyncAckDto]:
        """
        Retrieve the synchronization acknowledgments for the current session.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[SyncAckDto]


        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )
        client.sync.get_sync_ack()
        """
        _response = self._raw_client.get_sync_ack(request_options=request_options)
        return _response.data

    def send_sync_ack(
        self, *, acks: typing.Sequence[str], request_options: typing.Optional[RequestOptions] = None
    ) -> None:
        """
        Send a list of synchronization acknowledgements to confirm that the latest changes have been received.

        Parameters
        ----------
        acks : typing.Sequence[str]
            Acknowledgment IDs (max 1000)

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )
        client.sync.send_sync_ack(
            acks=["acks"],
        )
        """
        _response = self._raw_client.send_sync_ack(acks=acks, request_options=request_options)
        return _response.data

    def delete_sync_ack(
        self,
        *,
        types: typing.Optional[typing.Sequence[SyncEntityType]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Delete specific synchronization acknowledgments.

        Parameters
        ----------
        types : typing.Optional[typing.Sequence[SyncEntityType]]
            Sync entity types to delete acks for

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )
        client.sync.delete_sync_ack()
        """
        _response = self._raw_client.delete_sync_ack(types=types, request_options=request_options)
        return _response.data

    def get_sync_stream(
        self,
        *,
        types: typing.Sequence[SyncRequestType],
        reset: typing.Optional[bool] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Retrieve a JSON lines streamed response of changes for synchronization. This endpoint is used by the mobile app to efficiently stay up to date with changes.

        Parameters
        ----------
        types : typing.Sequence[SyncRequestType]
            Sync request types

        reset : typing.Optional[bool]
            Reset sync state

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import FernApi, SyncRequestType

        client = FernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )
        client.sync.get_sync_stream(
            types=[SyncRequestType.ALBUMS_V1],
        )
        """
        _response = self._raw_client.get_sync_stream(types=types, reset=reset, request_options=request_options)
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

    async def get_sync_ack(self, *, request_options: typing.Optional[RequestOptions] = None) -> typing.List[SyncAckDto]:
        """
        Retrieve the synchronization acknowledgments for the current session.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[SyncAckDto]


        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.sync.get_sync_ack()


        asyncio.run(main())
        """
        _response = await self._raw_client.get_sync_ack(request_options=request_options)
        return _response.data

    async def send_sync_ack(
        self, *, acks: typing.Sequence[str], request_options: typing.Optional[RequestOptions] = None
    ) -> None:
        """
        Send a list of synchronization acknowledgements to confirm that the latest changes have been received.

        Parameters
        ----------
        acks : typing.Sequence[str]
            Acknowledgment IDs (max 1000)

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
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.sync.send_sync_ack(
                acks=["acks"],
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.send_sync_ack(acks=acks, request_options=request_options)
        return _response.data

    async def delete_sync_ack(
        self,
        *,
        types: typing.Optional[typing.Sequence[SyncEntityType]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Delete specific synchronization acknowledgments.

        Parameters
        ----------
        types : typing.Optional[typing.Sequence[SyncEntityType]]
            Sync entity types to delete acks for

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
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.sync.delete_sync_ack()


        asyncio.run(main())
        """
        _response = await self._raw_client.delete_sync_ack(types=types, request_options=request_options)
        return _response.data

    async def get_sync_stream(
        self,
        *,
        types: typing.Sequence[SyncRequestType],
        reset: typing.Optional[bool] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Retrieve a JSON lines streamed response of changes for synchronization. This endpoint is used by the mobile app to efficiently stay up to date with changes.

        Parameters
        ----------
        types : typing.Sequence[SyncRequestType]
            Sync request types

        reset : typing.Optional[bool]
            Reset sync state

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi, SyncRequestType

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.sync.get_sync_stream(
                types=[SyncRequestType.ALBUMS_V1],
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_sync_stream(types=types, reset=reset, request_options=request_options)
        return _response.data
