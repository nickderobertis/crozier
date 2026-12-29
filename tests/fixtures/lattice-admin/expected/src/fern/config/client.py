

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.config_dump import ConfigDump
from ..types.log_level import LogLevel
from ..types.log_level_level import LogLevelLevel
from .raw_client import AsyncRawConfigClient, RawConfigClient
from .types.get_filters_response import GetFiltersResponse
from .types.list_listeners_response import ListListenersResponse
from .types.validate_config_response import ValidateConfigResponse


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

    def list_listeners(self, *, request_options: typing.Optional[RequestOptions] = None) -> ListListenersResponse:
        """
        Returns configured listeners

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ListListenersResponse
            List of listeners

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
        )
        client.config.list_listeners()
        """
        _response = self._raw_client.list_listeners(request_options=request_options)
        return _response.data

    def get_config_dump(self, *, request_options: typing.Optional[RequestOptions] = None) -> ConfigDump:
        """
        Returns the current runtime configuration

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ConfigDump
            Configuration dump

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
        )
        client.config.get_config_dump()
        """
        _response = self._raw_client.get_config_dump(request_options=request_options)
        return _response.data

    def get_log_level(self, *, request_options: typing.Optional[RequestOptions] = None) -> LogLevel:
        """
        Returns the current logging level

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        LogLevel
            Current log level

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
        )
        client.config.get_log_level()
        """
        _response = self._raw_client.get_log_level(request_options=request_options)
        return _response.data

    def set_log_level(
        self, *, level: LogLevelLevel, request_options: typing.Optional[RequestOptions] = None
    ) -> LogLevel:
        """
        Updates the logging level dynamically

        Parameters
        ----------
        level : LogLevelLevel
            Log level

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        LogLevel
            Log level updated

        Examples
        --------
        from fern import FernApi, LogLevelLevel

        client = FernApi(
            api_key="YOUR_API_KEY",
        )
        client.config.set_log_level(
            level=LogLevelLevel.DEBUG,
        )
        """
        _response = self._raw_client.set_log_level(level=level, request_options=request_options)
        return _response.data

    def get_filters(self, *, request_options: typing.Optional[RequestOptions] = None) -> GetFiltersResponse:
        """
        Returns information about all active filter chains and their filters

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        GetFiltersResponse
            Filter chain information

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
        )
        client.config.get_filters()
        """
        _response = self._raw_client.get_filters(request_options=request_options)
        return _response.data

    def validate_config(
        self, *, request: str, request_options: typing.Optional[RequestOptions] = None
    ) -> ValidateConfigResponse:
        """
        Validates a YAML configuration without applying it. Returns errors and warnings.

        Parameters
        ----------
        request : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ValidateConfigResponse
            Validation result

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
        )
        client.config.validate_config(
            request="string",
        )
        """
        _response = self._raw_client.validate_config(request=request, request_options=request_options)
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

    async def list_listeners(self, *, request_options: typing.Optional[RequestOptions] = None) -> ListListenersResponse:
        """
        Returns configured listeners

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ListListenersResponse
            List of listeners

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.config.list_listeners()


        asyncio.run(main())
        """
        _response = await self._raw_client.list_listeners(request_options=request_options)
        return _response.data

    async def get_config_dump(self, *, request_options: typing.Optional[RequestOptions] = None) -> ConfigDump:
        """
        Returns the current runtime configuration

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ConfigDump
            Configuration dump

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.config.get_config_dump()


        asyncio.run(main())
        """
        _response = await self._raw_client.get_config_dump(request_options=request_options)
        return _response.data

    async def get_log_level(self, *, request_options: typing.Optional[RequestOptions] = None) -> LogLevel:
        """
        Returns the current logging level

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        LogLevel
            Current log level

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.config.get_log_level()


        asyncio.run(main())
        """
        _response = await self._raw_client.get_log_level(request_options=request_options)
        return _response.data

    async def set_log_level(
        self, *, level: LogLevelLevel, request_options: typing.Optional[RequestOptions] = None
    ) -> LogLevel:
        """
        Updates the logging level dynamically

        Parameters
        ----------
        level : LogLevelLevel
            Log level

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        LogLevel
            Log level updated

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi, LogLevelLevel

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.config.set_log_level(
                level=LogLevelLevel.DEBUG,
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.set_log_level(level=level, request_options=request_options)
        return _response.data

    async def get_filters(self, *, request_options: typing.Optional[RequestOptions] = None) -> GetFiltersResponse:
        """
        Returns information about all active filter chains and their filters

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        GetFiltersResponse
            Filter chain information

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.config.get_filters()


        asyncio.run(main())
        """
        _response = await self._raw_client.get_filters(request_options=request_options)
        return _response.data

    async def validate_config(
        self, *, request: str, request_options: typing.Optional[RequestOptions] = None
    ) -> ValidateConfigResponse:
        """
        Validates a YAML configuration without applying it. Returns errors and warnings.

        Parameters
        ----------
        request : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ValidateConfigResponse
            Validation result

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.config.validate_config(
                request="string",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.validate_config(request=request, request_options=request_options)
        return _response.data
