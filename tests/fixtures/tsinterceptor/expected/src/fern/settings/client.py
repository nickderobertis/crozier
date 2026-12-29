

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.mcp_host_settings import McpHostSettings
from ..types.mcp_host_settings_server_info import McpHostSettingsServerInfo
from .raw_client import AsyncRawSettingsClient, RawSettingsClient
from .types.get_client_settings_response import GetClientSettingsResponse
from .types.put_app_settings_response import PutAppSettingsResponse


OMIT = typing.cast(typing.Any, ...)


class SettingsClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawSettingsClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawSettingsClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawSettingsClient
        """
        return self._raw_client

    def get_mcp_host_settings_server_info_instructions(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> McpHostSettings:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        McpHostSettings
            MCP host settings

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.settings.get_mcp_host_settings_server_info_instructions()
        """
        _response = self._raw_client.get_mcp_host_settings_server_info_instructions(request_options=request_options)
        return _response.data

    def update_mcp_host_settings(
        self,
        *,
        server_info: typing.Optional[McpHostSettingsServerInfo] = OMIT,
        instructions: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Parameters
        ----------
        server_info : typing.Optional[McpHostSettingsServerInfo]

        instructions : typing.Optional[str]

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
        client.settings.update_mcp_host_settings()
        """
        _response = self._raw_client.update_mcp_host_settings(
            server_info=server_info, instructions=instructions, request_options=request_options
        )
        return _response.data

    def get_application_settings(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.Dict[str, typing.Any]:
        """
        Returns persisted settings plus resolvedPublicBaseUrl for the MCP interceptor URL.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.Dict[str, typing.Any]

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.settings.get_application_settings()
        """
        _response = self._raw_client.get_application_settings(request_options=request_options)
        return _response.data

    def update_application_settings(
        self,
        *,
        message_retention_days: typing.Optional[int] = OMIT,
        alert_retention_days: typing.Optional[int] = OMIT,
        external_base_url: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> PutAppSettingsResponse:
        """
        Parameters
        ----------
        message_retention_days : typing.Optional[int]

        alert_retention_days : typing.Optional[int]

        external_base_url : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        PutAppSettingsResponse

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.settings.update_application_settings()
        """
        _response = self._raw_client.update_application_settings(
            message_retention_days=message_retention_days,
            alert_retention_days=alert_retention_days,
            external_base_url=external_base_url,
            request_options=request_options,
        )
        return _response.data

    def get_ui_client_settings(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> GetClientSettingsResponse:
        """
        Requires a valid session cookie or `Authorization: Bearer` with a tenant API key.
        Unauthenticated requests receive 401 (caller may fall back to defaults).

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        GetClientSettingsResponse

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.settings.get_ui_client_settings()
        """
        _response = self._raw_client.get_ui_client_settings(request_options=request_options)
        return _response.data


class AsyncSettingsClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawSettingsClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawSettingsClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawSettingsClient
        """
        return self._raw_client

    async def get_mcp_host_settings_server_info_instructions(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> McpHostSettings:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        McpHostSettings
            MCP host settings

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.settings.get_mcp_host_settings_server_info_instructions()


        asyncio.run(main())
        """
        _response = await self._raw_client.get_mcp_host_settings_server_info_instructions(
            request_options=request_options
        )
        return _response.data

    async def update_mcp_host_settings(
        self,
        *,
        server_info: typing.Optional[McpHostSettingsServerInfo] = OMIT,
        instructions: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Parameters
        ----------
        server_info : typing.Optional[McpHostSettingsServerInfo]

        instructions : typing.Optional[str]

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
            await client.settings.update_mcp_host_settings()


        asyncio.run(main())
        """
        _response = await self._raw_client.update_mcp_host_settings(
            server_info=server_info, instructions=instructions, request_options=request_options
        )
        return _response.data

    async def get_application_settings(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.Dict[str, typing.Any]:
        """
        Returns persisted settings plus resolvedPublicBaseUrl for the MCP interceptor URL.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.Dict[str, typing.Any]

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.settings.get_application_settings()


        asyncio.run(main())
        """
        _response = await self._raw_client.get_application_settings(request_options=request_options)
        return _response.data

    async def update_application_settings(
        self,
        *,
        message_retention_days: typing.Optional[int] = OMIT,
        alert_retention_days: typing.Optional[int] = OMIT,
        external_base_url: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> PutAppSettingsResponse:
        """
        Parameters
        ----------
        message_retention_days : typing.Optional[int]

        alert_retention_days : typing.Optional[int]

        external_base_url : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        PutAppSettingsResponse

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.settings.update_application_settings()


        asyncio.run(main())
        """
        _response = await self._raw_client.update_application_settings(
            message_retention_days=message_retention_days,
            alert_retention_days=alert_retention_days,
            external_base_url=external_base_url,
            request_options=request_options,
        )
        return _response.data

    async def get_ui_client_settings(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> GetClientSettingsResponse:
        """
        Requires a valid session cookie or `Authorization: Bearer` with a tenant API key.
        Unauthenticated requests receive 401 (caller may fall back to defaults).

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        GetClientSettingsResponse

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.settings.get_ui_client_settings()


        asyncio.run(main())
        """
        _response = await self._raw_client.get_ui_client_settings(request_options=request_options)
        return _response.data
