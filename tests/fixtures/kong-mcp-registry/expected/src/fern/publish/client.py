

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.icon import Icon
from ..types.package import Package
from ..types.remote_transport import RemoteTransport
from ..types.repository import Repository
from ..types.server_detail_meta import ServerDetailMeta
from ..types.server_response import ServerResponse
from .raw_client import AsyncRawPublishClient, RawPublishClient


OMIT = typing.cast(typing.Any, ...)


class PublishClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawPublishClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawPublishClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawPublishClient
        """
        return self._raw_client

    def update_specific_mcp_server_version_optional(
        self,
        server_name: str,
        version_: str,
        *,
        name: str,
        description: str,
        version: str,
        title: typing.Optional[str] = OMIT,
        repository: typing.Optional[Repository] = OMIT,
        website_url: typing.Optional[str] = OMIT,
        icons: typing.Optional[typing.Sequence[Icon]] = OMIT,
        schema: typing.Optional[str] = OMIT,
        packages: typing.Optional[typing.Sequence[Package]] = OMIT,
        remotes: typing.Optional[typing.Sequence[RemoteTransport]] = OMIT,
        meta: typing.Optional[ServerDetailMeta] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> ServerResponse:
        """
        Update a specific version of an MCP server in the registry.

        **Note**: This endpoint is optional for registry implementations and is not implemented by the official MCP registry. It is included in the specification to standardize the update mechanism for registry implementations that choose to support it.

        Authentication mechanism is registry-specific and may vary between implementations.

        Parameters
        ----------
        server_name : str
            URL-encoded server name (e.g., "com.example%2Fmy-server")

        version_ : str
            URL-encoded version to update (e.g., "1.0.0" or "1.0.0%2B20130313144700" for versions with build metadata)

        name : str
            Server name in reverse-DNS format. Must contain exactly one forward slash separating namespace from server name.

        description : str
            Clear human-readable explanation of server functionality. Should focus on capabilities, not implementation details.

        version : str
            Version string for this server. SHOULD follow semantic versioning (e.g., '1.0.2', '2.1.0-alpha'). Equivalent of Implementation.version in MCP specification. Non-semantic versions are allowed but may not sort predictably. Version ranges are rejected (e.g., '^1.2.3', '~1.2.3', '>=1.2.3', '1.x', '1.*').

        title : typing.Optional[str]
            Optional human-readable title or display name for the MCP server. MCP subregistries or clients MAY choose to use this for display purposes.

        repository : typing.Optional[Repository]
            Optional repository metadata for the MCP server source code. Recommended for transparency and security inspection.

        website_url : typing.Optional[str]
            Optional URL to the server's homepage, documentation, or project website. This provides a central link for users to learn more about the server. Particularly useful when the server has custom installation instructions or setup requirements.

        icons : typing.Optional[typing.Sequence[Icon]]
            Optional set of sized icons that the client can display in a user interface. Clients that support rendering icons MUST support at least the following MIME types: image/png and image/jpeg (safe, universal compatibility). Clients SHOULD also support: image/svg+xml (scalable but requires security precautions) and image/webp (modern, efficient format).

        schema : typing.Optional[str]
            JSON Schema URI for this server.json format

        packages : typing.Optional[typing.Sequence[Package]]

        remotes : typing.Optional[typing.Sequence[RemoteTransport]]

        meta : typing.Optional[ServerDetailMeta]
            Extension metadata using reverse DNS namespacing for vendor-specific data

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ServerResponse
            Successfully updated server version

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.publish.update_specific_mcp_server_version_optional(
            server_name="com.example%2Fmy-server",
            version_="1.0.0",
            name="io.github.user/weather",
            description="MCP server providing weather data and forecasts via OpenWeatherMap API",
            version="1.0.2",
        )
        """
        _response = self._raw_client.update_specific_mcp_server_version_optional(
            server_name,
            version_,
            name=name,
            description=description,
            version=version,
            title=title,
            repository=repository,
            website_url=website_url,
            icons=icons,
            schema=schema,
            packages=packages,
            remotes=remotes,
            meta=meta,
            request_options=request_options,
        )
        return _response.data

    def delete_specific_mcp_server_version_optional(
        self, server_name: str, version: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> ServerResponse:
        """
        Delete a specific version of an MCP server from the registry.

        **Note**: This endpoint is optional for registry implementations and is not implemented by the official MCP registry. It is included in the specification to standardize the deletion mechanism for registry implementations that choose to support it.

        Authentication mechanism is registry-specific and may vary between implementations.

        Parameters
        ----------
        server_name : str
            URL-encoded server name (e.g., "com.example%2Fmy-server")

        version : str
            URL-encoded version to delete (e.g., "1.0.0" or "1.0.0%2B20130313144700" for versions with build metadata)

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ServerResponse
            Successfully deleted server version

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.publish.delete_specific_mcp_server_version_optional(
            server_name="com.example%2Fmy-server",
            version="1.0.0",
        )
        """
        _response = self._raw_client.delete_specific_mcp_server_version_optional(
            server_name, version, request_options=request_options
        )
        return _response.data

    def publish_mcp_server_optional(
        self,
        *,
        name: str,
        description: str,
        version: str,
        title: typing.Optional[str] = OMIT,
        repository: typing.Optional[Repository] = OMIT,
        website_url: typing.Optional[str] = OMIT,
        icons: typing.Optional[typing.Sequence[Icon]] = OMIT,
        schema: typing.Optional[str] = OMIT,
        packages: typing.Optional[typing.Sequence[Package]] = OMIT,
        remotes: typing.Optional[typing.Sequence[RemoteTransport]] = OMIT,
        meta: typing.Optional[ServerDetailMeta] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> ServerResponse:
        """
        Publish a new MCP server to the registry or update an existing one.

        **Note**: This endpoint is optional for registry implementations. Read-only registries may not provide this functionality.

        Authentication mechanism is registry-specific and may vary between implementations.

        Parameters
        ----------
        name : str
            Server name in reverse-DNS format. Must contain exactly one forward slash separating namespace from server name.

        description : str
            Clear human-readable explanation of server functionality. Should focus on capabilities, not implementation details.

        version : str
            Version string for this server. SHOULD follow semantic versioning (e.g., '1.0.2', '2.1.0-alpha'). Equivalent of Implementation.version in MCP specification. Non-semantic versions are allowed but may not sort predictably. Version ranges are rejected (e.g., '^1.2.3', '~1.2.3', '>=1.2.3', '1.x', '1.*').

        title : typing.Optional[str]
            Optional human-readable title or display name for the MCP server. MCP subregistries or clients MAY choose to use this for display purposes.

        repository : typing.Optional[Repository]
            Optional repository metadata for the MCP server source code. Recommended for transparency and security inspection.

        website_url : typing.Optional[str]
            Optional URL to the server's homepage, documentation, or project website. This provides a central link for users to learn more about the server. Particularly useful when the server has custom installation instructions or setup requirements.

        icons : typing.Optional[typing.Sequence[Icon]]
            Optional set of sized icons that the client can display in a user interface. Clients that support rendering icons MUST support at least the following MIME types: image/png and image/jpeg (safe, universal compatibility). Clients SHOULD also support: image/svg+xml (scalable but requires security precautions) and image/webp (modern, efficient format).

        schema : typing.Optional[str]
            JSON Schema URI for this server.json format

        packages : typing.Optional[typing.Sequence[Package]]

        remotes : typing.Optional[typing.Sequence[RemoteTransport]]

        meta : typing.Optional[ServerDetailMeta]
            Extension metadata using reverse DNS namespacing for vendor-specific data

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ServerResponse
            Successfully published server

        Examples
        --------
        from fern import (
            FernApi,
            LocalTransport_Stdio,
            Package,
            Repository,
            ServerDetailMeta,
        )

        client = FernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.publish.publish_mcp_server_optional(
            name="io.modelcontextprotocol/filesystem",
            description="Node.js server implementing Model Context Protocol (MCP) for filesystem operations.",
            title="Filesystem",
            repository=Repository(
                url="https://github.com/modelcontextprotocol/servers",
                source="github",
            ),
            version="1.0.2",
            packages=[
                Package(
                    registry_type="npm",
                    registry_base_url="https://registry.npmjs.org",
                    identifier="@modelcontextprotocol/server-filesystem",
                    version="1.0.2",
                    transport=LocalTransport_Stdio(),
                )
            ],
            meta=ServerDetailMeta(
                io_modelcontextprotocol_registry_publisher_provided={
                    "tool": "publisher-cli",
                    "version": "1.2.3",
                    "buildInfo": {
                        "commit": "abc123def456",
                        "timestamp": "2023-12-01T10:30:00Z",
                    },
                },
            ),
        )
        """
        _response = self._raw_client.publish_mcp_server_optional(
            name=name,
            description=description,
            version=version,
            title=title,
            repository=repository,
            website_url=website_url,
            icons=icons,
            schema=schema,
            packages=packages,
            remotes=remotes,
            meta=meta,
            request_options=request_options,
        )
        return _response.data


class AsyncPublishClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawPublishClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawPublishClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawPublishClient
        """
        return self._raw_client

    async def update_specific_mcp_server_version_optional(
        self,
        server_name: str,
        version_: str,
        *,
        name: str,
        description: str,
        version: str,
        title: typing.Optional[str] = OMIT,
        repository: typing.Optional[Repository] = OMIT,
        website_url: typing.Optional[str] = OMIT,
        icons: typing.Optional[typing.Sequence[Icon]] = OMIT,
        schema: typing.Optional[str] = OMIT,
        packages: typing.Optional[typing.Sequence[Package]] = OMIT,
        remotes: typing.Optional[typing.Sequence[RemoteTransport]] = OMIT,
        meta: typing.Optional[ServerDetailMeta] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> ServerResponse:
        """
        Update a specific version of an MCP server in the registry.

        **Note**: This endpoint is optional for registry implementations and is not implemented by the official MCP registry. It is included in the specification to standardize the update mechanism for registry implementations that choose to support it.

        Authentication mechanism is registry-specific and may vary between implementations.

        Parameters
        ----------
        server_name : str
            URL-encoded server name (e.g., "com.example%2Fmy-server")

        version_ : str
            URL-encoded version to update (e.g., "1.0.0" or "1.0.0%2B20130313144700" for versions with build metadata)

        name : str
            Server name in reverse-DNS format. Must contain exactly one forward slash separating namespace from server name.

        description : str
            Clear human-readable explanation of server functionality. Should focus on capabilities, not implementation details.

        version : str
            Version string for this server. SHOULD follow semantic versioning (e.g., '1.0.2', '2.1.0-alpha'). Equivalent of Implementation.version in MCP specification. Non-semantic versions are allowed but may not sort predictably. Version ranges are rejected (e.g., '^1.2.3', '~1.2.3', '>=1.2.3', '1.x', '1.*').

        title : typing.Optional[str]
            Optional human-readable title or display name for the MCP server. MCP subregistries or clients MAY choose to use this for display purposes.

        repository : typing.Optional[Repository]
            Optional repository metadata for the MCP server source code. Recommended for transparency and security inspection.

        website_url : typing.Optional[str]
            Optional URL to the server's homepage, documentation, or project website. This provides a central link for users to learn more about the server. Particularly useful when the server has custom installation instructions or setup requirements.

        icons : typing.Optional[typing.Sequence[Icon]]
            Optional set of sized icons that the client can display in a user interface. Clients that support rendering icons MUST support at least the following MIME types: image/png and image/jpeg (safe, universal compatibility). Clients SHOULD also support: image/svg+xml (scalable but requires security precautions) and image/webp (modern, efficient format).

        schema : typing.Optional[str]
            JSON Schema URI for this server.json format

        packages : typing.Optional[typing.Sequence[Package]]

        remotes : typing.Optional[typing.Sequence[RemoteTransport]]

        meta : typing.Optional[ServerDetailMeta]
            Extension metadata using reverse DNS namespacing for vendor-specific data

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ServerResponse
            Successfully updated server version

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.publish.update_specific_mcp_server_version_optional(
                server_name="com.example%2Fmy-server",
                version_="1.0.0",
                name="io.github.user/weather",
                description="MCP server providing weather data and forecasts via OpenWeatherMap API",
                version="1.0.2",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.update_specific_mcp_server_version_optional(
            server_name,
            version_,
            name=name,
            description=description,
            version=version,
            title=title,
            repository=repository,
            website_url=website_url,
            icons=icons,
            schema=schema,
            packages=packages,
            remotes=remotes,
            meta=meta,
            request_options=request_options,
        )
        return _response.data

    async def delete_specific_mcp_server_version_optional(
        self, server_name: str, version: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> ServerResponse:
        """
        Delete a specific version of an MCP server from the registry.

        **Note**: This endpoint is optional for registry implementations and is not implemented by the official MCP registry. It is included in the specification to standardize the deletion mechanism for registry implementations that choose to support it.

        Authentication mechanism is registry-specific and may vary between implementations.

        Parameters
        ----------
        server_name : str
            URL-encoded server name (e.g., "com.example%2Fmy-server")

        version : str
            URL-encoded version to delete (e.g., "1.0.0" or "1.0.0%2B20130313144700" for versions with build metadata)

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ServerResponse
            Successfully deleted server version

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.publish.delete_specific_mcp_server_version_optional(
                server_name="com.example%2Fmy-server",
                version="1.0.0",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.delete_specific_mcp_server_version_optional(
            server_name, version, request_options=request_options
        )
        return _response.data

    async def publish_mcp_server_optional(
        self,
        *,
        name: str,
        description: str,
        version: str,
        title: typing.Optional[str] = OMIT,
        repository: typing.Optional[Repository] = OMIT,
        website_url: typing.Optional[str] = OMIT,
        icons: typing.Optional[typing.Sequence[Icon]] = OMIT,
        schema: typing.Optional[str] = OMIT,
        packages: typing.Optional[typing.Sequence[Package]] = OMIT,
        remotes: typing.Optional[typing.Sequence[RemoteTransport]] = OMIT,
        meta: typing.Optional[ServerDetailMeta] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> ServerResponse:
        """
        Publish a new MCP server to the registry or update an existing one.

        **Note**: This endpoint is optional for registry implementations. Read-only registries may not provide this functionality.

        Authentication mechanism is registry-specific and may vary between implementations.

        Parameters
        ----------
        name : str
            Server name in reverse-DNS format. Must contain exactly one forward slash separating namespace from server name.

        description : str
            Clear human-readable explanation of server functionality. Should focus on capabilities, not implementation details.

        version : str
            Version string for this server. SHOULD follow semantic versioning (e.g., '1.0.2', '2.1.0-alpha'). Equivalent of Implementation.version in MCP specification. Non-semantic versions are allowed but may not sort predictably. Version ranges are rejected (e.g., '^1.2.3', '~1.2.3', '>=1.2.3', '1.x', '1.*').

        title : typing.Optional[str]
            Optional human-readable title or display name for the MCP server. MCP subregistries or clients MAY choose to use this for display purposes.

        repository : typing.Optional[Repository]
            Optional repository metadata for the MCP server source code. Recommended for transparency and security inspection.

        website_url : typing.Optional[str]
            Optional URL to the server's homepage, documentation, or project website. This provides a central link for users to learn more about the server. Particularly useful when the server has custom installation instructions or setup requirements.

        icons : typing.Optional[typing.Sequence[Icon]]
            Optional set of sized icons that the client can display in a user interface. Clients that support rendering icons MUST support at least the following MIME types: image/png and image/jpeg (safe, universal compatibility). Clients SHOULD also support: image/svg+xml (scalable but requires security precautions) and image/webp (modern, efficient format).

        schema : typing.Optional[str]
            JSON Schema URI for this server.json format

        packages : typing.Optional[typing.Sequence[Package]]

        remotes : typing.Optional[typing.Sequence[RemoteTransport]]

        meta : typing.Optional[ServerDetailMeta]
            Extension metadata using reverse DNS namespacing for vendor-specific data

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ServerResponse
            Successfully published server

        Examples
        --------
        import asyncio

        from fern import (
            AsyncFernApi,
            LocalTransport_Stdio,
            Package,
            Repository,
            ServerDetailMeta,
        )

        client = AsyncFernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.publish.publish_mcp_server_optional(
                name="io.modelcontextprotocol/filesystem",
                description="Node.js server implementing Model Context Protocol (MCP) for filesystem operations.",
                title="Filesystem",
                repository=Repository(
                    url="https://github.com/modelcontextprotocol/servers",
                    source="github",
                ),
                version="1.0.2",
                packages=[
                    Package(
                        registry_type="npm",
                        registry_base_url="https://registry.npmjs.org",
                        identifier="@modelcontextprotocol/server-filesystem",
                        version="1.0.2",
                        transport=LocalTransport_Stdio(),
                    )
                ],
                meta=ServerDetailMeta(
                    io_modelcontextprotocol_registry_publisher_provided={
                        "tool": "publisher-cli",
                        "version": "1.2.3",
                        "buildInfo": {
                            "commit": "abc123def456",
                            "timestamp": "2023-12-01T10:30:00Z",
                        },
                    },
                ),
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.publish_mcp_server_optional(
            name=name,
            description=description,
            version=version,
            title=title,
            repository=repository,
            website_url=website_url,
            icons=icons,
            schema=schema,
            packages=packages,
            remotes=remotes,
            meta=meta,
            request_options=request_options,
        )
        return _response.data
