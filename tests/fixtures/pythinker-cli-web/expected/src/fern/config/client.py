

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.config_toml import ConfigToml
from ..types.global_config import GlobalConfig
from ..types.update_config_toml_response import UpdateConfigTomlResponse
from ..types.update_global_config_response import UpdateGlobalConfigResponse
from .raw_client import AsyncRawConfigClient, RawConfigClient


OMIT = typing.cast(typing.Any, ...)


class ConfigClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawConfigClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawConfigClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawConfigClient
        """
        return self._raw_client

    def get_global_config(self, *, request_options: typing.Optional[RequestOptions] = None) -> GlobalConfig:
        """
        Get global (pythinker-code) config snapshot.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        GlobalConfig
            Successful Response

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            base_url="https://yourhost.com/path/to/api",
        )
        client.config.get_global_config()
        """
        _response = self._raw_client.get_global_config(request_options=request_options)
        return _response.data

    def update_global_config(
        self,
        *,
        default_model: typing.Optional[str] = OMIT,
        default_thinking: typing.Optional[bool] = OMIT,
        restart_running_sessions: typing.Optional[bool] = OMIT,
        force_restart_busy_sessions: typing.Optional[bool] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> UpdateGlobalConfigResponse:
        """
        Update global (pythinker-code) default model/thinking.

        Parameters
        ----------
        default_model : typing.Optional[str]
            New default model key

        default_thinking : typing.Optional[bool]
            New default thinking mode

        restart_running_sessions : typing.Optional[bool]
            Whether to restart running sessions

        force_restart_busy_sessions : typing.Optional[bool]
            Whether to force restart busy sessions

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        UpdateGlobalConfigResponse
            Successful Response

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            base_url="https://yourhost.com/path/to/api",
        )
        client.config.update_global_config()
        """
        _response = self._raw_client.update_global_config(
            default_model=default_model,
            default_thinking=default_thinking,
            restart_running_sessions=restart_running_sessions,
            force_restart_busy_sessions=force_restart_busy_sessions,
            request_options=request_options,
        )
        return _response.data

    def get_config_toml(self, *, request_options: typing.Optional[RequestOptions] = None) -> ConfigToml:
        """
        Get pythinker-code config.toml.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ConfigToml
            Successful Response

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            base_url="https://yourhost.com/path/to/api",
        )
        client.config.get_config_toml()
        """
        _response = self._raw_client.get_config_toml(request_options=request_options)
        return _response.data

    def update_config_toml(
        self, *, content: str, request_options: typing.Optional[RequestOptions] = None
    ) -> UpdateConfigTomlResponse:
        """
        Update pythinker-code config.toml.

        Parameters
        ----------
        content : str
            New TOML content

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        UpdateConfigTomlResponse
            Successful Response

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            base_url="https://yourhost.com/path/to/api",
        )
        client.config.update_config_toml(
            content="content",
        )
        """
        _response = self._raw_client.update_config_toml(content=content, request_options=request_options)
        return _response.data


class AsyncConfigClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawConfigClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawConfigClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawConfigClient
        """
        return self._raw_client

    async def get_global_config(self, *, request_options: typing.Optional[RequestOptions] = None) -> GlobalConfig:
        """
        Get global (pythinker-code) config snapshot.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        GlobalConfig
            Successful Response

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.config.get_global_config()


        asyncio.run(main())
        """
        _response = await self._raw_client.get_global_config(request_options=request_options)
        return _response.data

    async def update_global_config(
        self,
        *,
        default_model: typing.Optional[str] = OMIT,
        default_thinking: typing.Optional[bool] = OMIT,
        restart_running_sessions: typing.Optional[bool] = OMIT,
        force_restart_busy_sessions: typing.Optional[bool] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> UpdateGlobalConfigResponse:
        """
        Update global (pythinker-code) default model/thinking.

        Parameters
        ----------
        default_model : typing.Optional[str]
            New default model key

        default_thinking : typing.Optional[bool]
            New default thinking mode

        restart_running_sessions : typing.Optional[bool]
            Whether to restart running sessions

        force_restart_busy_sessions : typing.Optional[bool]
            Whether to force restart busy sessions

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        UpdateGlobalConfigResponse
            Successful Response

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.config.update_global_config()


        asyncio.run(main())
        """
        _response = await self._raw_client.update_global_config(
            default_model=default_model,
            default_thinking=default_thinking,
            restart_running_sessions=restart_running_sessions,
            force_restart_busy_sessions=force_restart_busy_sessions,
            request_options=request_options,
        )
        return _response.data

    async def get_config_toml(self, *, request_options: typing.Optional[RequestOptions] = None) -> ConfigToml:
        """
        Get pythinker-code config.toml.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ConfigToml
            Successful Response

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.config.get_config_toml()


        asyncio.run(main())
        """
        _response = await self._raw_client.get_config_toml(request_options=request_options)
        return _response.data

    async def update_config_toml(
        self, *, content: str, request_options: typing.Optional[RequestOptions] = None
    ) -> UpdateConfigTomlResponse:
        """
        Update pythinker-code config.toml.

        Parameters
        ----------
        content : str
            New TOML content

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        UpdateConfigTomlResponse
            Successful Response

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.config.update_config_toml(
                content="content",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.update_config_toml(content=content, request_options=request_options)
        return _response.data
