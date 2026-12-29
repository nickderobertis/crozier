

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.check_options import CheckOptions
from ..types.check_task import CheckTask
from .raw_client import AsyncRawCheckClient, RawCheckClient


OMIT = typing.cast(typing.Any, ...)


class CheckClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawCheckClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawCheckClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawCheckClient
        """
        return self._raw_client

    def create_book_source_check_task(
        self,
        *,
        source_ids: typing.Sequence[str],
        options: typing.Optional[CheckOptions] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> CheckTask:
        """
        Parameters
        ----------
        source_ids : typing.Sequence[str]

        options : typing.Optional[CheckOptions]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        CheckTask
            Check task accepted.

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.check.create_book_source_check_task(
            source_ids=["sourceIds"],
        )
        """
        _response = self._raw_client.create_book_source_check_task(
            source_ids=source_ids, options=options, request_options=request_options
        )
        return _response.data

    def get_check_task(self, task_id: str, *, request_options: typing.Optional[RequestOptions] = None) -> CheckTask:
        """
        Parameters
        ----------
        task_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        CheckTask
            Check task.

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.check.get_check_task(
            task_id="taskId",
        )
        """
        _response = self._raw_client.get_check_task(task_id, request_options=request_options)
        return _response.data

    def cancel_check_task(self, task_id: str, *, request_options: typing.Optional[RequestOptions] = None) -> CheckTask:
        """
        Parameters
        ----------
        task_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        CheckTask
            Check task cancellation requested.

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.check.cancel_check_task(
            task_id="taskId",
        )
        """
        _response = self._raw_client.cancel_check_task(task_id, request_options=request_options)
        return _response.data

    def stream_check_task_events(
        self, task_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.Iterator[str]:
        """
        Parameters
        ----------
        task_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Yields
        ------
        typing.Iterator[str]
            Server-sent check events.

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        response = client.check.stream_check_task_events(
            task_id="taskId",
        )
        for chunk in response:
            yield chunk
        """
        with self._raw_client.stream_check_task_events(task_id, request_options=request_options) as r:
            yield from r.data


class AsyncCheckClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawCheckClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawCheckClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawCheckClient
        """
        return self._raw_client

    async def create_book_source_check_task(
        self,
        *,
        source_ids: typing.Sequence[str],
        options: typing.Optional[CheckOptions] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> CheckTask:
        """
        Parameters
        ----------
        source_ids : typing.Sequence[str]

        options : typing.Optional[CheckOptions]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        CheckTask
            Check task accepted.

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.check.create_book_source_check_task(
                source_ids=["sourceIds"],
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.create_book_source_check_task(
            source_ids=source_ids, options=options, request_options=request_options
        )
        return _response.data

    async def get_check_task(
        self, task_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> CheckTask:
        """
        Parameters
        ----------
        task_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        CheckTask
            Check task.

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.check.get_check_task(
                task_id="taskId",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_check_task(task_id, request_options=request_options)
        return _response.data

    async def cancel_check_task(
        self, task_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> CheckTask:
        """
        Parameters
        ----------
        task_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        CheckTask
            Check task cancellation requested.

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.check.cancel_check_task(
                task_id="taskId",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.cancel_check_task(task_id, request_options=request_options)
        return _response.data

    async def stream_check_task_events(
        self, task_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.AsyncIterator[str]:
        """
        Parameters
        ----------
        task_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Yields
        ------
        typing.AsyncIterator[str]
            Server-sent check events.

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            response = client.check.stream_check_task_events(
                task_id="taskId",
            )
            async for chunk in response:
                yield chunk


        asyncio.run(main())
        """
        async with self._raw_client.stream_check_task_events(task_id, request_options=request_options) as r:
            async for _chunk in r.data:
                yield _chunk
