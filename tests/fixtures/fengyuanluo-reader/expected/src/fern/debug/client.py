

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.debug_mode import DebugMode
from ..types.debug_session import DebugSession
from .raw_client import AsyncRawDebugClient, RawDebugClient


OMIT = typing.cast(typing.Any, ...)


class DebugClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawDebugClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawDebugClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawDebugClient
        """
        return self._raw_client

    def create_debug_session(
        self,
        *,
        source_id: str,
        mode: DebugMode,
        keyword: typing.Optional[str] = OMIT,
        url: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> DebugSession:
        """
        Parameters
        ----------
        source_id : str

        mode : DebugMode

        keyword : typing.Optional[str]

        url : typing.Optional[str]
            Required for info_url, toc_url, content_url, or discovery_url modes.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        DebugSession
            Debug session accepted.

        Examples
        --------
        from fern import DebugMode, FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.debug.create_debug_session(
            source_id="src_qidian",
            mode=DebugMode.KEYWORD,
            keyword="斗破苍穹",
        )
        """
        _response = self._raw_client.create_debug_session(
            source_id=source_id, mode=mode, keyword=keyword, url=url, request_options=request_options
        )
        return _response.data

    def get_debug_session(
        self, session_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> DebugSession:
        """
        Parameters
        ----------
        session_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        DebugSession
            Debug session.

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.debug.get_debug_session(
            session_id="sessionId",
        )
        """
        _response = self._raw_client.get_debug_session(session_id, request_options=request_options)
        return _response.data

    def cancel_debug_session(
        self, session_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> DebugSession:
        """
        Parameters
        ----------
        session_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        DebugSession
            Debug session cancellation requested.

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.debug.cancel_debug_session(
            session_id="sessionId",
        )
        """
        _response = self._raw_client.cancel_debug_session(session_id, request_options=request_options)
        return _response.data

    def stream_debug_session_events(
        self, session_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.Iterator[str]:
        """
        Parameters
        ----------
        session_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Yields
        ------
        typing.Iterator[str]
            Server-sent debug events.

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        response = client.debug.stream_debug_session_events(
            session_id="sessionId",
        )
        for chunk in response:
            yield chunk
        """
        with self._raw_client.stream_debug_session_events(session_id, request_options=request_options) as r:
            yield from r.data


class AsyncDebugClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawDebugClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawDebugClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawDebugClient
        """
        return self._raw_client

    async def create_debug_session(
        self,
        *,
        source_id: str,
        mode: DebugMode,
        keyword: typing.Optional[str] = OMIT,
        url: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> DebugSession:
        """
        Parameters
        ----------
        source_id : str

        mode : DebugMode

        keyword : typing.Optional[str]

        url : typing.Optional[str]
            Required for info_url, toc_url, content_url, or discovery_url modes.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        DebugSession
            Debug session accepted.

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi, DebugMode

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.debug.create_debug_session(
                source_id="src_qidian",
                mode=DebugMode.KEYWORD,
                keyword="斗破苍穹",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.create_debug_session(
            source_id=source_id, mode=mode, keyword=keyword, url=url, request_options=request_options
        )
        return _response.data

    async def get_debug_session(
        self, session_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> DebugSession:
        """
        Parameters
        ----------
        session_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        DebugSession
            Debug session.

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.debug.get_debug_session(
                session_id="sessionId",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_debug_session(session_id, request_options=request_options)
        return _response.data

    async def cancel_debug_session(
        self, session_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> DebugSession:
        """
        Parameters
        ----------
        session_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        DebugSession
            Debug session cancellation requested.

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.debug.cancel_debug_session(
                session_id="sessionId",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.cancel_debug_session(session_id, request_options=request_options)
        return _response.data

    async def stream_debug_session_events(
        self, session_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.AsyncIterator[str]:
        """
        Parameters
        ----------
        session_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Yields
        ------
        typing.AsyncIterator[str]
            Server-sent debug events.

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            response = client.debug.stream_debug_session_events(
                session_id="sessionId",
            )
            async for chunk in response:
                yield chunk


        asyncio.run(main())
        """
        async with self._raw_client.stream_debug_session_events(session_id, request_options=request_options) as r:
            async for _chunk in r.data:
                yield _chunk
