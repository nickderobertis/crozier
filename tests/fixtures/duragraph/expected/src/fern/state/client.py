

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.thread_history_entry import ThreadHistoryEntry
from ..types.thread_state_response import ThreadStateResponse
from .raw_client import AsyncRawStateClient, RawStateClient
from .types.create_checkpoint_response import CreateCheckpointResponse


OMIT = typing.cast(typing.Any, ...)


class StateClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawStateClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawStateClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawStateClient
        """
        return self._raw_client

    def get_thread_state(
        self, thread_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> ThreadStateResponse:
        """
        Parameters
        ----------
        thread_id : str
            The thread ID

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ThreadStateResponse
            Thread state

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.state.get_thread_state(
            thread_id="thread_id",
        )
        """
        _response = self._raw_client.get_thread_state(thread_id, request_options=request_options)
        return _response.data

    def update_thread_state(
        self,
        thread_id: str,
        *,
        values: typing.Dict[str, typing.Any],
        as_node: typing.Optional[str] = OMIT,
        checkpoint_ns: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> ThreadStateResponse:
        """
        Parameters
        ----------
        thread_id : str
            The thread ID

        values : typing.Dict[str, typing.Any]

        as_node : typing.Optional[str]

        checkpoint_ns : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ThreadStateResponse
            State updated

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.state.update_thread_state(
            thread_id="thread_id",
            values={"key": "value"},
        )
        """
        _response = self._raw_client.update_thread_state(
            thread_id, values=values, as_node=as_node, checkpoint_ns=checkpoint_ns, request_options=request_options
        )
        return _response.data

    def get_state_at_checkpoint(
        self, thread_id: str, checkpoint_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> ThreadStateResponse:
        """
        Parameters
        ----------
        thread_id : str
            The thread ID

        checkpoint_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ThreadStateResponse
            State at checkpoint

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.state.get_state_at_checkpoint(
            thread_id="thread_id",
            checkpoint_id="checkpoint_id",
        )
        """
        _response = self._raw_client.get_state_at_checkpoint(thread_id, checkpoint_id, request_options=request_options)
        return _response.data

    def create_checkpoint(
        self, thread_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> CreateCheckpointResponse:
        """
        Parameters
        ----------
        thread_id : str
            The thread ID

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        CreateCheckpointResponse
            Checkpoint created

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.state.create_checkpoint(
            thread_id="thread_id",
        )
        """
        _response = self._raw_client.create_checkpoint(thread_id, request_options=request_options)
        return _response.data

    def get_thread_history(
        self,
        thread_id: str,
        *,
        limit: typing.Optional[int] = None,
        before: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> typing.List[ThreadHistoryEntry]:
        """
        Parameters
        ----------
        thread_id : str
            The thread ID

        limit : typing.Optional[int]

        before : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[ThreadHistoryEntry]
            Thread history

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.state.get_thread_history(
            thread_id="thread_id",
        )
        """
        _response = self._raw_client.get_thread_history(
            thread_id, limit=limit, before=before, request_options=request_options
        )
        return _response.data

    def query_thread_history(
        self,
        thread_id: str,
        *,
        checkpoint_ns: typing.Optional[str] = OMIT,
        limit: typing.Optional[int] = OMIT,
        before: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> typing.List[ThreadHistoryEntry]:
        """
        Parameters
        ----------
        thread_id : str
            The thread ID

        checkpoint_ns : typing.Optional[str]

        limit : typing.Optional[int]

        before : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[ThreadHistoryEntry]
            Thread history

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.state.query_thread_history(
            thread_id="thread_id",
        )
        """
        _response = self._raw_client.query_thread_history(
            thread_id, checkpoint_ns=checkpoint_ns, limit=limit, before=before, request_options=request_options
        )
        return _response.data


class AsyncStateClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawStateClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawStateClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawStateClient
        """
        return self._raw_client

    async def get_thread_state(
        self, thread_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> ThreadStateResponse:
        """
        Parameters
        ----------
        thread_id : str
            The thread ID

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ThreadStateResponse
            Thread state

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.state.get_thread_state(
                thread_id="thread_id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_thread_state(thread_id, request_options=request_options)
        return _response.data

    async def update_thread_state(
        self,
        thread_id: str,
        *,
        values: typing.Dict[str, typing.Any],
        as_node: typing.Optional[str] = OMIT,
        checkpoint_ns: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> ThreadStateResponse:
        """
        Parameters
        ----------
        thread_id : str
            The thread ID

        values : typing.Dict[str, typing.Any]

        as_node : typing.Optional[str]

        checkpoint_ns : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ThreadStateResponse
            State updated

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.state.update_thread_state(
                thread_id="thread_id",
                values={"key": "value"},
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.update_thread_state(
            thread_id, values=values, as_node=as_node, checkpoint_ns=checkpoint_ns, request_options=request_options
        )
        return _response.data

    async def get_state_at_checkpoint(
        self, thread_id: str, checkpoint_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> ThreadStateResponse:
        """
        Parameters
        ----------
        thread_id : str
            The thread ID

        checkpoint_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ThreadStateResponse
            State at checkpoint

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.state.get_state_at_checkpoint(
                thread_id="thread_id",
                checkpoint_id="checkpoint_id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_state_at_checkpoint(
            thread_id, checkpoint_id, request_options=request_options
        )
        return _response.data

    async def create_checkpoint(
        self, thread_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> CreateCheckpointResponse:
        """
        Parameters
        ----------
        thread_id : str
            The thread ID

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        CreateCheckpointResponse
            Checkpoint created

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.state.create_checkpoint(
                thread_id="thread_id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.create_checkpoint(thread_id, request_options=request_options)
        return _response.data

    async def get_thread_history(
        self,
        thread_id: str,
        *,
        limit: typing.Optional[int] = None,
        before: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> typing.List[ThreadHistoryEntry]:
        """
        Parameters
        ----------
        thread_id : str
            The thread ID

        limit : typing.Optional[int]

        before : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[ThreadHistoryEntry]
            Thread history

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.state.get_thread_history(
                thread_id="thread_id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_thread_history(
            thread_id, limit=limit, before=before, request_options=request_options
        )
        return _response.data

    async def query_thread_history(
        self,
        thread_id: str,
        *,
        checkpoint_ns: typing.Optional[str] = OMIT,
        limit: typing.Optional[int] = OMIT,
        before: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> typing.List[ThreadHistoryEntry]:
        """
        Parameters
        ----------
        thread_id : str
            The thread ID

        checkpoint_ns : typing.Optional[str]

        limit : typing.Optional[int]

        before : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[ThreadHistoryEntry]
            Thread history

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.state.query_thread_history(
                thread_id="thread_id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.query_thread_history(
            thread_id, checkpoint_ns=checkpoint_ns, limit=limit, before=before, request_options=request_options
        )
        return _response.data
