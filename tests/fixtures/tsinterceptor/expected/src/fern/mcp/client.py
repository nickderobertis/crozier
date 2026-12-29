

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from .raw_client import AsyncRawMcpClient, RawMcpClient


class McpClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawMcpClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawMcpClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawMcpClient
        """
        return self._raw_client

    def mcp_streamable_http_sse_stream(self, *, request_options: typing.Optional[RequestOptions] = None) -> None:
        """
        Established for an existing MCP session (`mcp-session-id` header).

        Parameters
        ----------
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
        client.mcp.mcp_streamable_http_sse_stream()
        """
        _response = self._raw_client.mcp_streamable_http_sse_stream(request_options=request_options)
        return _response.data

    def mcp_streamable_http_interceptor_host(self, *, request_options: typing.Optional[RequestOptions] = None) -> None:
        """
        MCP Streamable HTTP transport for `interceptors/list` and `interceptor/invoke`.
        Requires `Authorization: Bearer` with a tenant API key on every HTTP request.
        See `docs/mcp-interceptor-design.md`.

        Parameters
        ----------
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
        client.mcp.mcp_streamable_http_interceptor_host()
        """
        _response = self._raw_client.mcp_streamable_http_interceptor_host(request_options=request_options)
        return _response.data


class AsyncMcpClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawMcpClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawMcpClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawMcpClient
        """
        return self._raw_client

    async def mcp_streamable_http_sse_stream(self, *, request_options: typing.Optional[RequestOptions] = None) -> None:
        """
        Established for an existing MCP session (`mcp-session-id` header).

        Parameters
        ----------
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
            await client.mcp.mcp_streamable_http_sse_stream()


        asyncio.run(main())
        """
        _response = await self._raw_client.mcp_streamable_http_sse_stream(request_options=request_options)
        return _response.data

    async def mcp_streamable_http_interceptor_host(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> None:
        """
        MCP Streamable HTTP transport for `interceptors/list` and `interceptor/invoke`.
        Requires `Authorization: Bearer` with a tenant API key on every HTTP request.
        See `docs/mcp-interceptor-design.md`.

        Parameters
        ----------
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
            await client.mcp.mcp_streamable_http_interceptor_host()


        asyncio.run(main())
        """
        _response = await self._raw_client.mcp_streamable_http_interceptor_host(request_options=request_options)
        return _response.data
