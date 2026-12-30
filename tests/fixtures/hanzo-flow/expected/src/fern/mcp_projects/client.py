

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.auth_settings import AuthSettings
from ..types.mcp_project_response import McpProjectResponse
from ..types.mcp_settings import McpSettings
from .raw_client import AsyncRawMcpProjectsClient, RawMcpProjectsClient


OMIT = typing.cast(typing.Any, ...)


class McpProjectsClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawMcpProjectsClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawMcpProjectsClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawMcpProjectsClient
        """
        return self._raw_client

    def list_project_tools(
        self,
        project_id: str,
        *,
        mcp_enabled: typing.Optional[bool] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> typing.Optional[McpProjectResponse]:
        """
        List all tools in a project that are enabled for MCP.

        Parameters
        ----------
        project_id : str

        mcp_enabled : typing.Optional[bool]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.Optional[McpProjectResponse]
            Successful Response

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.mcp_projects.list_project_tools(
            project_id="project_id",
        )
        """
        _response = self._raw_client.list_project_tools(
            project_id, mcp_enabled=mcp_enabled, request_options=request_options
        )
        return _response.data

    def handle_project_messages(
        self, project_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.Any:
        """
        Handle POST messages for a project-specific MCP server.

        Parameters
        ----------
        project_id : str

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
        client.mcp_projects.handle_project_messages(
            project_id="project_id",
        )
        """
        _response = self._raw_client.handle_project_messages(project_id, request_options=request_options)
        return _response.data

    def update_project_mcp_settings(
        self,
        project_id: str,
        *,
        settings: typing.Sequence[McpSettings],
        auth_settings: typing.Optional[AuthSettings] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> typing.Any:
        """
        Update the MCP settings of all flows in a project and project-level auth settings.

        On MCP Composer failure, this endpoint should return with a 200 status code and an error message in
        the body of the response to display to the user.

        Parameters
        ----------
        project_id : str

        settings : typing.Sequence[McpSettings]

        auth_settings : typing.Optional[AuthSettings]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.Any
            Successful Response

        Examples
        --------
        from fern import FernApi, McpSettings

        client = FernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.mcp_projects.update_project_mcp_settings(
            project_id="project_id",
            settings=[
                McpSettings(
                    id="id",
                )
            ],
        )
        """
        _response = self._raw_client.update_project_mcp_settings(
            project_id, settings=settings, auth_settings=auth_settings, request_options=request_options
        )
        return _response.data

    def handle_project_sse(self, project_id: str, *, request_options: typing.Optional[RequestOptions] = None) -> str:
        """
        Handle SSE connections for a specific project.

        Parameters
        ----------
        project_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        str
            Successful Response

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.mcp_projects.handle_project_sse(
            project_id="project_id",
        )
        """
        _response = self._raw_client.handle_project_sse(project_id, request_options=request_options)
        return _response.data

    def handle_project_messages_with_slash(
        self, project_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.Any:
        """
        Handle POST messages for a project-specific MCP server with trailing slash.

        Parameters
        ----------
        project_id : str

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
        client.mcp_projects.handle_project_messages_with_slash(
            project_id="project_id",
        )
        """
        _response = self._raw_client.handle_project_messages_with_slash(project_id, request_options=request_options)
        return _response.data

    def install_mcp_config(
        self, project_id: str, *, client: str, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.Any:
        """
        Install MCP server configuration for Cursor, Windsurf, or Claude.

        Parameters
        ----------
        project_id : str

        client : str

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
        client.mcp_projects.install_mcp_config(
            project_id="project_id",
            client="client",
        )
        """
        _response = self._raw_client.install_mcp_config(project_id, client=client, request_options=request_options)
        return _response.data

    def get_project_composer_url(
        self, project_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.Any:
        """
        Get the MCP Composer URL for a specific project.

        On failure, this endpoint should return with a 200 status code and an error message in
        the body of the response to display to the user.

        Parameters
        ----------
        project_id : str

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
        client.mcp_projects.get_project_composer_url(
            project_id="project_id",
        )
        """
        _response = self._raw_client.get_project_composer_url(project_id, request_options=request_options)
        return _response.data

    def check_installed_mcp_servers(
        self, project_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.Any:
        """
        Check if MCP server configuration is installed for this project in Cursor, Windsurf, or Claude.

        Parameters
        ----------
        project_id : str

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
        client.mcp_projects.check_installed_mcp_servers(
            project_id="project_id",
        )
        """
        _response = self._raw_client.check_installed_mcp_servers(project_id, request_options=request_options)
        return _response.data


class AsyncMcpProjectsClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawMcpProjectsClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawMcpProjectsClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawMcpProjectsClient
        """
        return self._raw_client

    async def list_project_tools(
        self,
        project_id: str,
        *,
        mcp_enabled: typing.Optional[bool] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> typing.Optional[McpProjectResponse]:
        """
        List all tools in a project that are enabled for MCP.

        Parameters
        ----------
        project_id : str

        mcp_enabled : typing.Optional[bool]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.Optional[McpProjectResponse]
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
            await client.mcp_projects.list_project_tools(
                project_id="project_id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.list_project_tools(
            project_id, mcp_enabled=mcp_enabled, request_options=request_options
        )
        return _response.data

    async def handle_project_messages(
        self, project_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.Any:
        """
        Handle POST messages for a project-specific MCP server.

        Parameters
        ----------
        project_id : str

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
            await client.mcp_projects.handle_project_messages(
                project_id="project_id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.handle_project_messages(project_id, request_options=request_options)
        return _response.data

    async def update_project_mcp_settings(
        self,
        project_id: str,
        *,
        settings: typing.Sequence[McpSettings],
        auth_settings: typing.Optional[AuthSettings] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> typing.Any:
        """
        Update the MCP settings of all flows in a project and project-level auth settings.

        On MCP Composer failure, this endpoint should return with a 200 status code and an error message in
        the body of the response to display to the user.

        Parameters
        ----------
        project_id : str

        settings : typing.Sequence[McpSettings]

        auth_settings : typing.Optional[AuthSettings]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.Any
            Successful Response

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi, McpSettings

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.mcp_projects.update_project_mcp_settings(
                project_id="project_id",
                settings=[
                    McpSettings(
                        id="id",
                    )
                ],
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.update_project_mcp_settings(
            project_id, settings=settings, auth_settings=auth_settings, request_options=request_options
        )
        return _response.data

    async def handle_project_sse(
        self, project_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> str:
        """
        Handle SSE connections for a specific project.

        Parameters
        ----------
        project_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        str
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
            await client.mcp_projects.handle_project_sse(
                project_id="project_id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.handle_project_sse(project_id, request_options=request_options)
        return _response.data

    async def handle_project_messages_with_slash(
        self, project_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.Any:
        """
        Handle POST messages for a project-specific MCP server with trailing slash.

        Parameters
        ----------
        project_id : str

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
            await client.mcp_projects.handle_project_messages_with_slash(
                project_id="project_id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.handle_project_messages_with_slash(
            project_id, request_options=request_options
        )
        return _response.data

    async def install_mcp_config(
        self, project_id: str, *, client: str, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.Any:
        """
        Install MCP server configuration for Cursor, Windsurf, or Claude.

        Parameters
        ----------
        project_id : str

        client : str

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
            await client.mcp_projects.install_mcp_config(
                project_id="project_id",
                client="client",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.install_mcp_config(
            project_id, client=client, request_options=request_options
        )
        return _response.data

    async def get_project_composer_url(
        self, project_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.Any:
        """
        Get the MCP Composer URL for a specific project.

        On failure, this endpoint should return with a 200 status code and an error message in
        the body of the response to display to the user.

        Parameters
        ----------
        project_id : str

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
            await client.mcp_projects.get_project_composer_url(
                project_id="project_id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_project_composer_url(project_id, request_options=request_options)
        return _response.data

    async def check_installed_mcp_servers(
        self, project_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.Any:
        """
        Check if MCP server configuration is installed for this project in Cursor, Windsurf, or Claude.

        Parameters
        ----------
        project_id : str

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
            await client.mcp_projects.check_installed_mcp_servers(
                project_id="project_id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.check_installed_mcp_servers(project_id, request_options=request_options)
        return _response.data
