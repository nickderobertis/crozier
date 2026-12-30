

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.feed_v2 import FeedV2
from ..types.video_collections import VideoCollections
from ..types.video_connection import VideoConnection
from .raw_client import AsyncRawVideoConnectionManagerV2Client, RawVideoConnectionManagerV2Client


OMIT = typing.cast(typing.Any, ...)


class VideoConnectionManagerV2Client:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawVideoConnectionManagerV2Client(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawVideoConnectionManagerV2Client:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawVideoConnectionManagerV2Client
        """
        return self._raw_client

    def get_video_connection(
        self, uid: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> VideoConnection:
        """
        Parameters
        ----------
        uid : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        VideoConnection
            OK

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.video_connection_manager_v2.get_video_connection(
            uid="uid",
        )
        """
        _response = self._raw_client.get_video_connection(uid, request_options=request_options)
        return _response.data

    def update_video_connection(
        self,
        uid: str,
        *,
        active: typing.Optional[bool] = OMIT,
        alias: typing.Optional[str] = OMIT,
        thumbnail: typing.Optional[str] = OMIT,
        classification: typing.Optional[str] = OMIT,
        feeds: typing.Optional[typing.Sequence[FeedV2]] = OMIT,
        uuid_: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Parameters
        ----------
        uid : str

        active : typing.Optional[bool]

        alias : typing.Optional[str]

        thumbnail : typing.Optional[str]

        classification : typing.Optional[str]

        feeds : typing.Optional[typing.Sequence[FeedV2]]

        uuid_ : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.video_connection_manager_v2.update_video_connection(
            uid="uid",
        )
        """
        _response = self._raw_client.update_video_connection(
            uid,
            active=active,
            alias=alias,
            thumbnail=thumbnail,
            classification=classification,
            feeds=feeds,
            uuid_=uuid_,
            request_options=request_options,
        )
        return _response.data

    def delete_video_connection(self, uid: str, *, request_options: typing.Optional[RequestOptions] = None) -> None:
        """
        Parameters
        ----------
        uid : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.video_connection_manager_v2.delete_video_connection(
            uid="uid",
        )
        """
        _response = self._raw_client.delete_video_connection(uid, request_options=request_options)
        return _response.data

    def get_video_collections(
        self, *, protocol: typing.Optional[str] = None, request_options: typing.Optional[RequestOptions] = None
    ) -> VideoCollections:
        """
        Parameters
        ----------
        protocol : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        VideoCollections
            OK

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.video_connection_manager_v2.get_video_collections()
        """
        _response = self._raw_client.get_video_collections(protocol=protocol, request_options=request_options)
        return _response.data

    def create_video_connection(
        self,
        *,
        video_connections: typing.Optional[typing.Sequence[VideoConnection]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Parameters
        ----------
        video_connections : typing.Optional[typing.Sequence[VideoConnection]]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.video_connection_manager_v2.create_video_connection()
        """
        _response = self._raw_client.create_video_connection(
            video_connections=video_connections, request_options=request_options
        )
        return _response.data


class AsyncVideoConnectionManagerV2Client:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawVideoConnectionManagerV2Client(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawVideoConnectionManagerV2Client:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawVideoConnectionManagerV2Client
        """
        return self._raw_client

    async def get_video_connection(
        self, uid: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> VideoConnection:
        """
        Parameters
        ----------
        uid : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        VideoConnection
            OK

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.video_connection_manager_v2.get_video_connection(
                uid="uid",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_video_connection(uid, request_options=request_options)
        return _response.data

    async def update_video_connection(
        self,
        uid: str,
        *,
        active: typing.Optional[bool] = OMIT,
        alias: typing.Optional[str] = OMIT,
        thumbnail: typing.Optional[str] = OMIT,
        classification: typing.Optional[str] = OMIT,
        feeds: typing.Optional[typing.Sequence[FeedV2]] = OMIT,
        uuid_: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Parameters
        ----------
        uid : str

        active : typing.Optional[bool]

        alias : typing.Optional[str]

        thumbnail : typing.Optional[str]

        classification : typing.Optional[str]

        feeds : typing.Optional[typing.Sequence[FeedV2]]

        uuid_ : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.video_connection_manager_v2.update_video_connection(
                uid="uid",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.update_video_connection(
            uid,
            active=active,
            alias=alias,
            thumbnail=thumbnail,
            classification=classification,
            feeds=feeds,
            uuid_=uuid_,
            request_options=request_options,
        )
        return _response.data

    async def delete_video_connection(
        self, uid: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> None:
        """
        Parameters
        ----------
        uid : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.video_connection_manager_v2.delete_video_connection(
                uid="uid",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.delete_video_connection(uid, request_options=request_options)
        return _response.data

    async def get_video_collections(
        self, *, protocol: typing.Optional[str] = None, request_options: typing.Optional[RequestOptions] = None
    ) -> VideoCollections:
        """
        Parameters
        ----------
        protocol : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        VideoCollections
            OK

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.video_connection_manager_v2.get_video_collections()


        asyncio.run(main())
        """
        _response = await self._raw_client.get_video_collections(protocol=protocol, request_options=request_options)
        return _response.data

    async def create_video_connection(
        self,
        *,
        video_connections: typing.Optional[typing.Sequence[VideoConnection]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Parameters
        ----------
        video_connections : typing.Optional[typing.Sequence[VideoConnection]]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.video_connection_manager_v2.create_video_connection()


        asyncio.run(main())
        """
        _response = await self._raw_client.create_video_connection(
            video_connections=video_connections, request_options=request_options
        )
        return _response.data
