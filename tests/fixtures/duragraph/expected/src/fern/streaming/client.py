

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.create_run_request_stream_mode_item import CreateRunRequestStreamModeItem
from ..types.stream_event import StreamEvent
from .raw_client import AsyncRawStreamingClient, RawStreamingClient


OMIT = typing.cast(typing.Any, ...)


class StreamingClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawStreamingClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawStreamingClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawStreamingClient
        """
        return self._raw_client

    def create_run_with_stream(
        self,
        thread_id_: str,
        *,
        assistant_id: str,
        thread_id: typing.Optional[str] = OMIT,
        input: typing.Optional[typing.Dict[str, typing.Any]] = OMIT,
        metadata: typing.Optional[typing.Dict[str, typing.Any]] = OMIT,
        config: typing.Optional[typing.Dict[str, typing.Any]] = OMIT,
        kwargs_: typing.Optional[typing.Dict[str, typing.Any]] = OMIT,
        stream_mode: typing.Optional[typing.Sequence[CreateRunRequestStreamModeItem]] = OMIT,
        on_completion: typing.Optional[str] = OMIT,
        interrupt_before: typing.Optional[typing.Sequence[str]] = OMIT,
        interrupt_after: typing.Optional[typing.Sequence[str]] = OMIT,
        webhook: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> typing.Iterator[StreamEvent]:
        """
        Parameters
        ----------
        thread_id_ : str
            The thread ID

        assistant_id : str

        thread_id : typing.Optional[str]

        input : typing.Optional[typing.Dict[str, typing.Any]]

        metadata : typing.Optional[typing.Dict[str, typing.Any]]

        config : typing.Optional[typing.Dict[str, typing.Any]]

        kwargs_ : typing.Optional[typing.Dict[str, typing.Any]]

        stream_mode : typing.Optional[typing.Sequence[CreateRunRequestStreamModeItem]]

        on_completion : typing.Optional[str]

        interrupt_before : typing.Optional[typing.Sequence[str]]
            Node IDs to interrupt before execution

        interrupt_after : typing.Optional[typing.Sequence[str]]
            Node IDs to interrupt after execution

        webhook : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Yields
        ------
        typing.Iterator[StreamEvent]
            Server-Sent Events stream

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        response = client.streaming.create_run_with_stream(
            thread_id_="thread_id",
            assistant_id="assistant_id",
        )
        for chunk in response:
            yield chunk
        """
        with self._raw_client.create_run_with_stream(
            thread_id_,
            assistant_id=assistant_id,
            thread_id=thread_id,
            input=input,
            metadata=metadata,
            config=config,
            kwargs_=kwargs_,
            stream_mode=stream_mode,
            on_completion=on_completion,
            interrupt_before=interrupt_before,
            interrupt_after=interrupt_after,
            webhook=webhook,
            request_options=request_options,
        ) as r:
            yield from r.data

    def stream_run(
        self, thread_id: str, run_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.Iterator[StreamEvent]:
        """
        Parameters
        ----------
        thread_id : str
            The thread ID

        run_id : str
            The run ID

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Yields
        ------
        typing.Iterator[StreamEvent]
            Server-Sent Events stream

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        response = client.streaming.stream_run(
            thread_id="thread_id",
            run_id="run_id",
        )
        for chunk in response:
            yield chunk
        """
        with self._raw_client.stream_run(thread_id, run_id, request_options=request_options) as r:
            yield from r.data

    def create_stateless_run_with_stream(
        self,
        *,
        assistant_id: str,
        thread_id: typing.Optional[str] = OMIT,
        input: typing.Optional[typing.Dict[str, typing.Any]] = OMIT,
        metadata: typing.Optional[typing.Dict[str, typing.Any]] = OMIT,
        config: typing.Optional[typing.Dict[str, typing.Any]] = OMIT,
        kwargs_: typing.Optional[typing.Dict[str, typing.Any]] = OMIT,
        stream_mode: typing.Optional[typing.Sequence[CreateRunRequestStreamModeItem]] = OMIT,
        on_completion: typing.Optional[str] = OMIT,
        interrupt_before: typing.Optional[typing.Sequence[str]] = OMIT,
        interrupt_after: typing.Optional[typing.Sequence[str]] = OMIT,
        webhook: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> typing.Iterator[StreamEvent]:
        """
        Parameters
        ----------
        assistant_id : str

        thread_id : typing.Optional[str]

        input : typing.Optional[typing.Dict[str, typing.Any]]

        metadata : typing.Optional[typing.Dict[str, typing.Any]]

        config : typing.Optional[typing.Dict[str, typing.Any]]

        kwargs_ : typing.Optional[typing.Dict[str, typing.Any]]

        stream_mode : typing.Optional[typing.Sequence[CreateRunRequestStreamModeItem]]

        on_completion : typing.Optional[str]

        interrupt_before : typing.Optional[typing.Sequence[str]]
            Node IDs to interrupt before execution

        interrupt_after : typing.Optional[typing.Sequence[str]]
            Node IDs to interrupt after execution

        webhook : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Yields
        ------
        typing.Iterator[StreamEvent]
            Server-Sent Events stream

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        response = client.streaming.create_stateless_run_with_stream(
            assistant_id="assistant_id",
        )
        for chunk in response:
            yield chunk
        """
        with self._raw_client.create_stateless_run_with_stream(
            assistant_id=assistant_id,
            thread_id=thread_id,
            input=input,
            metadata=metadata,
            config=config,
            kwargs_=kwargs_,
            stream_mode=stream_mode,
            on_completion=on_completion,
            interrupt_before=interrupt_before,
            interrupt_after=interrupt_after,
            webhook=webhook,
            request_options=request_options,
        ) as r:
            yield from r.data

    def stream_events(
        self, *, run_id: str, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.Iterator[StreamEvent]:
        """
        Parameters
        ----------
        run_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Yields
        ------
        typing.Iterator[StreamEvent]
            Server-Sent Events stream

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        response = client.streaming.stream_events(
            run_id="run_id",
        )
        for chunk in response:
            yield chunk
        """
        with self._raw_client.stream_events(run_id=run_id, request_options=request_options) as r:
            yield from r.data


class AsyncStreamingClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawStreamingClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawStreamingClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawStreamingClient
        """
        return self._raw_client

    async def create_run_with_stream(
        self,
        thread_id_: str,
        *,
        assistant_id: str,
        thread_id: typing.Optional[str] = OMIT,
        input: typing.Optional[typing.Dict[str, typing.Any]] = OMIT,
        metadata: typing.Optional[typing.Dict[str, typing.Any]] = OMIT,
        config: typing.Optional[typing.Dict[str, typing.Any]] = OMIT,
        kwargs_: typing.Optional[typing.Dict[str, typing.Any]] = OMIT,
        stream_mode: typing.Optional[typing.Sequence[CreateRunRequestStreamModeItem]] = OMIT,
        on_completion: typing.Optional[str] = OMIT,
        interrupt_before: typing.Optional[typing.Sequence[str]] = OMIT,
        interrupt_after: typing.Optional[typing.Sequence[str]] = OMIT,
        webhook: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> typing.AsyncIterator[StreamEvent]:
        """
        Parameters
        ----------
        thread_id_ : str
            The thread ID

        assistant_id : str

        thread_id : typing.Optional[str]

        input : typing.Optional[typing.Dict[str, typing.Any]]

        metadata : typing.Optional[typing.Dict[str, typing.Any]]

        config : typing.Optional[typing.Dict[str, typing.Any]]

        kwargs_ : typing.Optional[typing.Dict[str, typing.Any]]

        stream_mode : typing.Optional[typing.Sequence[CreateRunRequestStreamModeItem]]

        on_completion : typing.Optional[str]

        interrupt_before : typing.Optional[typing.Sequence[str]]
            Node IDs to interrupt before execution

        interrupt_after : typing.Optional[typing.Sequence[str]]
            Node IDs to interrupt after execution

        webhook : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Yields
        ------
        typing.AsyncIterator[StreamEvent]
            Server-Sent Events stream

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            response = client.streaming.create_run_with_stream(
                thread_id_="thread_id",
                assistant_id="assistant_id",
            )
            async for chunk in response:
                yield chunk


        asyncio.run(main())
        """
        async with self._raw_client.create_run_with_stream(
            thread_id_,
            assistant_id=assistant_id,
            thread_id=thread_id,
            input=input,
            metadata=metadata,
            config=config,
            kwargs_=kwargs_,
            stream_mode=stream_mode,
            on_completion=on_completion,
            interrupt_before=interrupt_before,
            interrupt_after=interrupt_after,
            webhook=webhook,
            request_options=request_options,
        ) as r:
            async for _chunk in r.data:
                yield _chunk

    async def stream_run(
        self, thread_id: str, run_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.AsyncIterator[StreamEvent]:
        """
        Parameters
        ----------
        thread_id : str
            The thread ID

        run_id : str
            The run ID

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Yields
        ------
        typing.AsyncIterator[StreamEvent]
            Server-Sent Events stream

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            response = client.streaming.stream_run(
                thread_id="thread_id",
                run_id="run_id",
            )
            async for chunk in response:
                yield chunk


        asyncio.run(main())
        """
        async with self._raw_client.stream_run(thread_id, run_id, request_options=request_options) as r:
            async for _chunk in r.data:
                yield _chunk

    async def create_stateless_run_with_stream(
        self,
        *,
        assistant_id: str,
        thread_id: typing.Optional[str] = OMIT,
        input: typing.Optional[typing.Dict[str, typing.Any]] = OMIT,
        metadata: typing.Optional[typing.Dict[str, typing.Any]] = OMIT,
        config: typing.Optional[typing.Dict[str, typing.Any]] = OMIT,
        kwargs_: typing.Optional[typing.Dict[str, typing.Any]] = OMIT,
        stream_mode: typing.Optional[typing.Sequence[CreateRunRequestStreamModeItem]] = OMIT,
        on_completion: typing.Optional[str] = OMIT,
        interrupt_before: typing.Optional[typing.Sequence[str]] = OMIT,
        interrupt_after: typing.Optional[typing.Sequence[str]] = OMIT,
        webhook: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> typing.AsyncIterator[StreamEvent]:
        """
        Parameters
        ----------
        assistant_id : str

        thread_id : typing.Optional[str]

        input : typing.Optional[typing.Dict[str, typing.Any]]

        metadata : typing.Optional[typing.Dict[str, typing.Any]]

        config : typing.Optional[typing.Dict[str, typing.Any]]

        kwargs_ : typing.Optional[typing.Dict[str, typing.Any]]

        stream_mode : typing.Optional[typing.Sequence[CreateRunRequestStreamModeItem]]

        on_completion : typing.Optional[str]

        interrupt_before : typing.Optional[typing.Sequence[str]]
            Node IDs to interrupt before execution

        interrupt_after : typing.Optional[typing.Sequence[str]]
            Node IDs to interrupt after execution

        webhook : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Yields
        ------
        typing.AsyncIterator[StreamEvent]
            Server-Sent Events stream

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            response = client.streaming.create_stateless_run_with_stream(
                assistant_id="assistant_id",
            )
            async for chunk in response:
                yield chunk


        asyncio.run(main())
        """
        async with self._raw_client.create_stateless_run_with_stream(
            assistant_id=assistant_id,
            thread_id=thread_id,
            input=input,
            metadata=metadata,
            config=config,
            kwargs_=kwargs_,
            stream_mode=stream_mode,
            on_completion=on_completion,
            interrupt_before=interrupt_before,
            interrupt_after=interrupt_after,
            webhook=webhook,
            request_options=request_options,
        ) as r:
            async for _chunk in r.data:
                yield _chunk

    async def stream_events(
        self, *, run_id: str, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.AsyncIterator[StreamEvent]:
        """
        Parameters
        ----------
        run_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Yields
        ------
        typing.AsyncIterator[StreamEvent]
            Server-Sent Events stream

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            response = client.streaming.stream_events(
                run_id="run_id",
            )
            async for chunk in response:
                yield chunk


        asyncio.run(main())
        """
        async with self._raw_client.stream_events(run_id=run_id, request_options=request_options) as r:
            async for _chunk in r.data:
                yield _chunk
