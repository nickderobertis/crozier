

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.command import Command
from ..types.create_run_request import CreateRunRequest
from ..types.create_run_request_stream_mode_item import CreateRunRequestStreamModeItem
from ..types.create_run_response import CreateRunResponse
from ..types.get_run_response import GetRunResponse
from .raw_client import AsyncRawRunsClient, RawRunsClient
from .types.cancel_run_response import CancelRunResponse
from .types.cancel_stateless_runs_response_item import CancelStatelessRunsResponseItem
from .types.resume_run_response import ResumeRunResponse


OMIT = typing.cast(typing.Any, ...)


class RunsClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawRunsClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawRunsClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawRunsClient
        """
        return self._raw_client

    def list_runs(
        self,
        thread_id: str,
        *,
        limit: typing.Optional[int] = None,
        offset: typing.Optional[int] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> typing.List[GetRunResponse]:
        """
        Parameters
        ----------
        thread_id : str
            The thread ID

        limit : typing.Optional[int]

        offset : typing.Optional[int]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[GetRunResponse]
            List of runs

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.runs.list_runs(
            thread_id="thread_id",
        )
        """
        _response = self._raw_client.list_runs(thread_id, limit=limit, offset=offset, request_options=request_options)
        return _response.data

    def create_run(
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
    ) -> CreateRunResponse:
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

        Returns
        -------
        CreateRunResponse
            Run created

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.runs.create_run(
            thread_id_="thread_id",
            assistant_id="asst_123",
            input={"message": "Hello, world!"},
        )
        """
        _response = self._raw_client.create_run(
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
        )
        return _response.data

    def get_run(
        self, thread_id: str, run_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> GetRunResponse:
        """
        Parameters
        ----------
        thread_id : str
            The thread ID

        run_id : str
            The run ID

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        GetRunResponse
            Run found

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.runs.get_run(
            thread_id="thread_id",
            run_id="run_id",
        )
        """
        _response = self._raw_client.get_run(thread_id, run_id, request_options=request_options)
        return _response.data

    def delete_run(
        self, thread_id: str, run_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> None:
        """
        Parameters
        ----------
        thread_id : str
            The thread ID

        run_id : str
            The run ID

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.runs.delete_run(
            thread_id="thread_id",
            run_id="run_id",
        )
        """
        _response = self._raw_client.delete_run(thread_id, run_id, request_options=request_options)
        return _response.data

    def cancel_run(
        self, thread_id: str, run_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> CancelRunResponse:
        """
        Parameters
        ----------
        thread_id : str
            The thread ID

        run_id : str
            The run ID

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        CancelRunResponse
            Run cancelled

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.runs.cancel_run(
            thread_id="thread_id",
            run_id="run_id",
        )
        """
        _response = self._raw_client.cancel_run(thread_id, run_id, request_options=request_options)
        return _response.data

    def resume_run(
        self,
        thread_id: str,
        run_id: str,
        *,
        input: typing.Optional[typing.Dict[str, typing.Any]] = OMIT,
        command: typing.Optional[Command] = OMIT,
        config: typing.Optional[typing.Dict[str, typing.Any]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> ResumeRunResponse:
        """
        Resume a run that is in requires_action state. Supports LangGraph Command pattern
        for human-in-the-loop workflows including state updates, resume values, and goto.

        Parameters
        ----------
        thread_id : str
            The thread ID

        run_id : str
            The run ID

        input : typing.Optional[typing.Dict[str, typing.Any]]
            Input to resume with

        command : typing.Optional[Command]

        config : typing.Optional[typing.Dict[str, typing.Any]]
            Config overrides for the resumed run

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ResumeRunResponse
            Run resumed

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.runs.resume_run(
            thread_id="thread_id",
            run_id="run_id",
        )
        """
        _response = self._raw_client.resume_run(
            thread_id, run_id, input=input, command=command, config=config, request_options=request_options
        )
        return _response.data

    def join_run(
        self,
        thread_id: str,
        run_id: str,
        *,
        timeout: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> GetRunResponse:
        """
        Parameters
        ----------
        thread_id : str
            The thread ID

        run_id : str
            The run ID

        timeout : typing.Optional[str]
            Timeout duration (e.g., 5m, 30s)

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        GetRunResponse
            Run completed

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.runs.join_run(
            thread_id="thread_id",
            run_id="run_id",
        )
        """
        _response = self._raw_client.join_run(thread_id, run_id, timeout=timeout, request_options=request_options)
        return _response.data

    def create_stateless_run(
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
    ) -> CreateRunResponse:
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

        Returns
        -------
        CreateRunResponse
            Run created

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.runs.create_stateless_run(
            assistant_id="assistant_id",
        )
        """
        _response = self._raw_client.create_stateless_run(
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
        )
        return _response.data

    def create_run_and_wait(
        self,
        *,
        assistant_id: str,
        timeout: typing.Optional[str] = None,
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
    ) -> GetRunResponse:
        """
        Parameters
        ----------
        assistant_id : str

        timeout : typing.Optional[str]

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

        Returns
        -------
        GetRunResponse
            Run completed

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.runs.create_run_and_wait(
            assistant_id="assistant_id",
        )
        """
        _response = self._raw_client.create_run_and_wait(
            assistant_id=assistant_id,
            timeout=timeout,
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
        )
        return _response.data

    def create_batch_runs(
        self, *, request: typing.Sequence[CreateRunRequest], request_options: typing.Optional[RequestOptions] = None
    ) -> typing.List[CreateRunResponse]:
        """
        Parameters
        ----------
        request : typing.Sequence[CreateRunRequest]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[CreateRunResponse]
            Runs created

        Examples
        --------
        from fern import CreateRunRequest, FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.runs.create_batch_runs(
            request=[
                CreateRunRequest(
                    assistant_id="assistant_id",
                )
            ],
        )
        """
        _response = self._raw_client.create_batch_runs(request=request, request_options=request_options)
        return _response.data

    def cancel_stateless_runs(
        self,
        *,
        run_ids: typing.Optional[typing.Sequence[str]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> typing.List[CancelStatelessRunsResponseItem]:
        """
        Parameters
        ----------
        run_ids : typing.Optional[typing.Sequence[str]]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[CancelStatelessRunsResponseItem]
            Cancellation results

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.runs.cancel_stateless_runs()
        """
        _response = self._raw_client.cancel_stateless_runs(run_ids=run_ids, request_options=request_options)
        return _response.data


class AsyncRunsClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawRunsClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawRunsClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawRunsClient
        """
        return self._raw_client

    async def list_runs(
        self,
        thread_id: str,
        *,
        limit: typing.Optional[int] = None,
        offset: typing.Optional[int] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> typing.List[GetRunResponse]:
        """
        Parameters
        ----------
        thread_id : str
            The thread ID

        limit : typing.Optional[int]

        offset : typing.Optional[int]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[GetRunResponse]
            List of runs

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.runs.list_runs(
                thread_id="thread_id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.list_runs(
            thread_id, limit=limit, offset=offset, request_options=request_options
        )
        return _response.data

    async def create_run(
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
    ) -> CreateRunResponse:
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

        Returns
        -------
        CreateRunResponse
            Run created

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.runs.create_run(
                thread_id_="thread_id",
                assistant_id="asst_123",
                input={"message": "Hello, world!"},
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.create_run(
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
        )
        return _response.data

    async def get_run(
        self, thread_id: str, run_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> GetRunResponse:
        """
        Parameters
        ----------
        thread_id : str
            The thread ID

        run_id : str
            The run ID

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        GetRunResponse
            Run found

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.runs.get_run(
                thread_id="thread_id",
                run_id="run_id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_run(thread_id, run_id, request_options=request_options)
        return _response.data

    async def delete_run(
        self, thread_id: str, run_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> None:
        """
        Parameters
        ----------
        thread_id : str
            The thread ID

        run_id : str
            The run ID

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
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.runs.delete_run(
                thread_id="thread_id",
                run_id="run_id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.delete_run(thread_id, run_id, request_options=request_options)
        return _response.data

    async def cancel_run(
        self, thread_id: str, run_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> CancelRunResponse:
        """
        Parameters
        ----------
        thread_id : str
            The thread ID

        run_id : str
            The run ID

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        CancelRunResponse
            Run cancelled

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.runs.cancel_run(
                thread_id="thread_id",
                run_id="run_id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.cancel_run(thread_id, run_id, request_options=request_options)
        return _response.data

    async def resume_run(
        self,
        thread_id: str,
        run_id: str,
        *,
        input: typing.Optional[typing.Dict[str, typing.Any]] = OMIT,
        command: typing.Optional[Command] = OMIT,
        config: typing.Optional[typing.Dict[str, typing.Any]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> ResumeRunResponse:
        """
        Resume a run that is in requires_action state. Supports LangGraph Command pattern
        for human-in-the-loop workflows including state updates, resume values, and goto.

        Parameters
        ----------
        thread_id : str
            The thread ID

        run_id : str
            The run ID

        input : typing.Optional[typing.Dict[str, typing.Any]]
            Input to resume with

        command : typing.Optional[Command]

        config : typing.Optional[typing.Dict[str, typing.Any]]
            Config overrides for the resumed run

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ResumeRunResponse
            Run resumed

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.runs.resume_run(
                thread_id="thread_id",
                run_id="run_id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.resume_run(
            thread_id, run_id, input=input, command=command, config=config, request_options=request_options
        )
        return _response.data

    async def join_run(
        self,
        thread_id: str,
        run_id: str,
        *,
        timeout: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> GetRunResponse:
        """
        Parameters
        ----------
        thread_id : str
            The thread ID

        run_id : str
            The run ID

        timeout : typing.Optional[str]
            Timeout duration (e.g., 5m, 30s)

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        GetRunResponse
            Run completed

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.runs.join_run(
                thread_id="thread_id",
                run_id="run_id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.join_run(thread_id, run_id, timeout=timeout, request_options=request_options)
        return _response.data

    async def create_stateless_run(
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
    ) -> CreateRunResponse:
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

        Returns
        -------
        CreateRunResponse
            Run created

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.runs.create_stateless_run(
                assistant_id="assistant_id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.create_stateless_run(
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
        )
        return _response.data

    async def create_run_and_wait(
        self,
        *,
        assistant_id: str,
        timeout: typing.Optional[str] = None,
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
    ) -> GetRunResponse:
        """
        Parameters
        ----------
        assistant_id : str

        timeout : typing.Optional[str]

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

        Returns
        -------
        GetRunResponse
            Run completed

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.runs.create_run_and_wait(
                assistant_id="assistant_id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.create_run_and_wait(
            assistant_id=assistant_id,
            timeout=timeout,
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
        )
        return _response.data

    async def create_batch_runs(
        self, *, request: typing.Sequence[CreateRunRequest], request_options: typing.Optional[RequestOptions] = None
    ) -> typing.List[CreateRunResponse]:
        """
        Parameters
        ----------
        request : typing.Sequence[CreateRunRequest]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[CreateRunResponse]
            Runs created

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi, CreateRunRequest

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.runs.create_batch_runs(
                request=[
                    CreateRunRequest(
                        assistant_id="assistant_id",
                    )
                ],
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.create_batch_runs(request=request, request_options=request_options)
        return _response.data

    async def cancel_stateless_runs(
        self,
        *,
        run_ids: typing.Optional[typing.Sequence[str]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> typing.List[CancelStatelessRunsResponseItem]:
        """
        Parameters
        ----------
        run_ids : typing.Optional[typing.Sequence[str]]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[CancelStatelessRunsResponseItem]
            Cancellation results

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.runs.cancel_stateless_runs()


        asyncio.run(main())
        """
        _response = await self._raw_client.cancel_stateless_runs(run_ids=run_ids, request_options=request_options)
        return _response.data
