

import datetime as dt
import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.server_list import ServerList
from ..types.server_response import ServerResponse
from .raw_client import AsyncRawServersClient, RawServersClient


class ServersClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawServersClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawServersClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawServersClient
        """
        return self._raw_client

    def list_mcp_servers(
        self,
        *,
        cursor: typing.Optional[str] = None,
        limit: typing.Optional[int] = None,
        search: typing.Optional[str] = None,
        updated_since: typing.Optional[dt.datetime] = None,
        version: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> ServerList:
        """
        Returns a list of all registered MCP servers

        Parameters
        ----------
        cursor : typing.Optional[str]
            Pagination cursor for retrieving next set of results.

            Cursors are opaque strings returned in the `metadata.nextCursor` field of paginated responses. Always use the exact cursor value returned by the API.

        limit : typing.Optional[int]
            Maximum number of items to return

        search : typing.Optional[str]
            Search servers by name (substring match)

        updated_since : typing.Optional[dt.datetime]
            Filter servers updated since timestamp (RFC3339 datetime)

        version : typing.Optional[str]
            Filter by version ('latest' for latest version, or an exact version like '1.2.3')

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ServerList
            A list of MCP servers

        Examples
        --------
        import datetime

        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.servers.list_mcp_servers(
            search="filesystem",
            updated_since=datetime.datetime.fromisoformat(
                "2025-08-07 13:15:04+00:00",
            ),
            version="1.2.3",
        )
        """
        _response = self._raw_client.list_mcp_servers(
            cursor=cursor,
            limit=limit,
            search=search,
            updated_since=updated_since,
            version=version,
            request_options=request_options,
        )
        return _response.data

    def list_all_versions_of_an_mcp_server(
        self, server_name: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> ServerList:
        """
        Returns all available versions for a specific MCP server, ordered by publication date (newest first)

        Parameters
        ----------
        server_name : str
            URL-encoded server name (e.g., "com.example%2Fmy-server")

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ServerList
            A list of all versions for the server

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.servers.list_all_versions_of_an_mcp_server(
            server_name="com.example%2Fmy-server",
        )
        """
        _response = self._raw_client.list_all_versions_of_an_mcp_server(server_name, request_options=request_options)
        return _response.data

    def get_specific_mcp_server_version(
        self, server_name: str, version: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> ServerResponse:
        """
        Returns detailed information about a specific version of an MCP server. Use the special version `latest` to get the latest version.

        Parameters
        ----------
        server_name : str
            URL-encoded server name (e.g., "com.example%2Fmy-server")

        version : str
            URL-encoded version to retrieve (e.g., "1.0.0" or "1.0.0%2B20130313144700" for versions with build metadata)

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ServerResponse
            Detailed server information

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.servers.get_specific_mcp_server_version(
            server_name="com.example%2Fmy-server",
            version="1.0.0",
        )
        """
        _response = self._raw_client.get_specific_mcp_server_version(
            server_name, version, request_options=request_options
        )
        return _response.data


class AsyncServersClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawServersClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawServersClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawServersClient
        """
        return self._raw_client

    async def list_mcp_servers(
        self,
        *,
        cursor: typing.Optional[str] = None,
        limit: typing.Optional[int] = None,
        search: typing.Optional[str] = None,
        updated_since: typing.Optional[dt.datetime] = None,
        version: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> ServerList:
        """
        Returns a list of all registered MCP servers

        Parameters
        ----------
        cursor : typing.Optional[str]
            Pagination cursor for retrieving next set of results.

            Cursors are opaque strings returned in the `metadata.nextCursor` field of paginated responses. Always use the exact cursor value returned by the API.

        limit : typing.Optional[int]
            Maximum number of items to return

        search : typing.Optional[str]
            Search servers by name (substring match)

        updated_since : typing.Optional[dt.datetime]
            Filter servers updated since timestamp (RFC3339 datetime)

        version : typing.Optional[str]
            Filter by version ('latest' for latest version, or an exact version like '1.2.3')

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ServerList
            A list of MCP servers

        Examples
        --------
        import asyncio
        import datetime

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.servers.list_mcp_servers(
                search="filesystem",
                updated_since=datetime.datetime.fromisoformat(
                    "2025-08-07 13:15:04+00:00",
                ),
                version="1.2.3",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.list_mcp_servers(
            cursor=cursor,
            limit=limit,
            search=search,
            updated_since=updated_since,
            version=version,
            request_options=request_options,
        )
        return _response.data

    async def list_all_versions_of_an_mcp_server(
        self, server_name: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> ServerList:
        """
        Returns all available versions for a specific MCP server, ordered by publication date (newest first)

        Parameters
        ----------
        server_name : str
            URL-encoded server name (e.g., "com.example%2Fmy-server")

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ServerList
            A list of all versions for the server

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.servers.list_all_versions_of_an_mcp_server(
                server_name="com.example%2Fmy-server",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.list_all_versions_of_an_mcp_server(
            server_name, request_options=request_options
        )
        return _response.data

    async def get_specific_mcp_server_version(
        self, server_name: str, version: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> ServerResponse:
        """
        Returns detailed information about a specific version of an MCP server. Use the special version `latest` to get the latest version.

        Parameters
        ----------
        server_name : str
            URL-encoded server name (e.g., "com.example%2Fmy-server")

        version : str
            URL-encoded version to retrieve (e.g., "1.0.0" or "1.0.0%2B20130313144700" for versions with build metadata)

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ServerResponse
            Detailed server information

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.servers.get_specific_mcp_server_version(
                server_name="com.example%2Fmy-server",
                version="1.0.0",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_specific_mcp_server_version(
            server_name, version, request_options=request_options
        )
        return _response.data
