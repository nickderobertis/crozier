

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from .raw_client import AsyncRawLogClient, RawLogClient


class LogClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawLogClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawLogClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawLogClient
        """
        return self._raw_client

    def stream_logs(self, *, request_options: typing.Optional[RequestOptions] = None) -> typing.Any:
        """
        HTTP/2 Server-Sent-Event (SSE) endpoint for streaming logs.

        It establishes a long-lived connection to the server and receives log messages in real-time.
        The client should use the header "Accept: text/event-stream".

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.Any
            Successful Response

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.log.stream_logs()
        """
        _response = self._raw_client.stream_logs(request_options=request_options)
        return _response.data

    def logs(
        self,
        *,
        lines_before: typing.Optional[int] = None,
        lines_after: typing.Optional[int] = None,
        timestamp: typing.Optional[int] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> typing.Any:
        """
        Parameters
        ----------
        lines_before : typing.Optional[int]
            The number of logs before the timestamp or the last log

        lines_after : typing.Optional[int]
            The number of logs after the timestamp

        timestamp : typing.Optional[int]
            The timestamp to start getting logs from

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.Any
            Successful Response

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.log.logs()
        """
        _response = self._raw_client.logs(
            lines_before=lines_before, lines_after=lines_after, timestamp=timestamp, request_options=request_options
        )
        return _response.data


class AsyncLogClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawLogClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawLogClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawLogClient
        """
        return self._raw_client

    async def stream_logs(self, *, request_options: typing.Optional[RequestOptions] = None) -> typing.Any:
        """
        HTTP/2 Server-Sent-Event (SSE) endpoint for streaming logs.

        It establishes a long-lived connection to the server and receives log messages in real-time.
        The client should use the header "Accept: text/event-stream".

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.Any
            Successful Response

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.log.stream_logs()


        asyncio.run(main())
        """
        _response = await self._raw_client.stream_logs(request_options=request_options)
        return _response.data

    async def logs(
        self,
        *,
        lines_before: typing.Optional[int] = None,
        lines_after: typing.Optional[int] = None,
        timestamp: typing.Optional[int] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> typing.Any:
        """
        Parameters
        ----------
        lines_before : typing.Optional[int]
            The number of logs before the timestamp or the last log

        lines_after : typing.Optional[int]
            The number of logs after the timestamp

        timestamp : typing.Optional[int]
            The timestamp to start getting logs from

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.Any
            Successful Response

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.log.logs()


        asyncio.run(main())
        """
        _response = await self._raw_client.logs(
            lines_before=lines_before, lines_after=lines_after, timestamp=timestamp, request_options=request_options
        )
        return _response.data
