

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.action_type import ActionType
from ..types.api_response_config_action_response import ApiResponseConfigActionResponse
from ..types.api_response_config_item_response import ApiResponseConfigItemResponse
from ..types.api_response_config_update_response import ApiResponseConfigUpdateResponse
from ..types.api_response_execute_and_save_response import ApiResponseExecuteAndSaveResponse
from ..types.api_response_reload_response import ApiResponseReloadResponse
from ..types.api_response_vec_config_history_response import ApiResponseVecConfigHistoryResponse
from ..types.api_response_vec_config_item_response import ApiResponseVecConfigItemResponse
from ..types.api_response_vec_config_schema import ApiResponseVecConfigSchema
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

    def list_configs(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> ApiResponseVecConfigItemResponse:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ApiResponseVecConfigItemResponse
            Runtime configuration

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            base_url="https://yourhost.com/path/to/api",
        )
        client.config.list_configs()
        """
        _response = self._raw_client.list_configs(request_options=request_options)
        return _response.data

    def reload_config(self, *, request_options: typing.Optional[RequestOptions] = None) -> ApiResponseReloadResponse:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ApiResponseReloadResponse
            Configuration reloaded

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            base_url="https://yourhost.com/path/to/api",
        )
        client.config.reload_config()
        """
        _response = self._raw_client.reload_config(request_options=request_options)
        return _response.data

    def get_config_schema(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> ApiResponseVecConfigSchema:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ApiResponseVecConfigSchema
            Configuration schema

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            base_url="https://yourhost.com/path/to/api",
        )
        client.config.get_config_schema()
        """
        _response = self._raw_client.get_config_schema(request_options=request_options)
        return _response.data

    def get_config(
        self, key: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> ApiResponseConfigItemResponse:
        """
        Parameters
        ----------
        key : str
            Configuration key

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ApiResponseConfigItemResponse
            Configuration item

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            base_url="https://yourhost.com/path/to/api",
        )
        client.config.get_config(
            key="key",
        )
        """
        _response = self._raw_client.get_config(key, request_options=request_options)
        return _response.data

    def update_config(
        self, key: str, *, value: str, request_options: typing.Optional[RequestOptions] = None
    ) -> ApiResponseConfigUpdateResponse:
        """
        Parameters
        ----------
        key : str
            Configuration key

        value : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ApiResponseConfigUpdateResponse
            Configuration updated

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            base_url="https://yourhost.com/path/to/api",
        )
        client.config.update_config(
            key="key",
            value="value",
        )
        """
        _response = self._raw_client.update_config(key, value=value, request_options=request_options)
        return _response.data

    def execute_config_action(
        self, key: str, *, action: ActionType, request_options: typing.Optional[RequestOptions] = None
    ) -> ApiResponseConfigActionResponse:
        """
        POST /admin/v1/config/{key}/action

        Parameters
        ----------
        key : str
            Configuration key

        action : ActionType

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ApiResponseConfigActionResponse
            Action result

        Examples
        --------
        from fern import ActionType, FernApi

        client = FernApi(
            base_url="https://yourhost.com/path/to/api",
        )
        client.config.execute_config_action(
            key="key",
            action=ActionType.GENERATE_TOKEN,
        )
        """
        _response = self._raw_client.execute_config_action(key, action=action, request_options=request_options)
        return _response.data

    def execute_and_save_config_action(
        self, key: str, *, action: ActionType, request_options: typing.Optional[RequestOptions] = None
    ) -> ApiResponseExecuteAndSaveResponse:
        """
        POST /admin/v1/config/{key}/execute-and-save

        Parameters
        ----------
        key : str
            Configuration key

        action : ActionType

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ApiResponseExecuteAndSaveResponse
            Action executed and value saved

        Examples
        --------
        from fern import ActionType, FernApi

        client = FernApi(
            base_url="https://yourhost.com/path/to/api",
        )
        client.config.execute_and_save_config_action(
            key="key",
            action=ActionType.GENERATE_TOKEN,
        )
        """
        _response = self._raw_client.execute_and_save_config_action(key, action=action, request_options=request_options)
        return _response.data

    def get_config_history(
        self, key: str, *, limit: typing.Optional[int] = None, request_options: typing.Optional[RequestOptions] = None
    ) -> ApiResponseVecConfigHistoryResponse:
        """
        Parameters
        ----------
        key : str
            Configuration key

        limit : typing.Optional[int]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ApiResponseVecConfigHistoryResponse
            Configuration history

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            base_url="https://yourhost.com/path/to/api",
        )
        client.config.get_config_history(
            key="key",
        )
        """
        _response = self._raw_client.get_config_history(key, limit=limit, request_options=request_options)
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

    async def list_configs(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> ApiResponseVecConfigItemResponse:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ApiResponseVecConfigItemResponse
            Runtime configuration

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.config.list_configs()


        asyncio.run(main())
        """
        _response = await self._raw_client.list_configs(request_options=request_options)
        return _response.data

    async def reload_config(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> ApiResponseReloadResponse:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ApiResponseReloadResponse
            Configuration reloaded

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.config.reload_config()


        asyncio.run(main())
        """
        _response = await self._raw_client.reload_config(request_options=request_options)
        return _response.data

    async def get_config_schema(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> ApiResponseVecConfigSchema:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ApiResponseVecConfigSchema
            Configuration schema

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.config.get_config_schema()


        asyncio.run(main())
        """
        _response = await self._raw_client.get_config_schema(request_options=request_options)
        return _response.data

    async def get_config(
        self, key: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> ApiResponseConfigItemResponse:
        """
        Parameters
        ----------
        key : str
            Configuration key

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ApiResponseConfigItemResponse
            Configuration item

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.config.get_config(
                key="key",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_config(key, request_options=request_options)
        return _response.data

    async def update_config(
        self, key: str, *, value: str, request_options: typing.Optional[RequestOptions] = None
    ) -> ApiResponseConfigUpdateResponse:
        """
        Parameters
        ----------
        key : str
            Configuration key

        value : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ApiResponseConfigUpdateResponse
            Configuration updated

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.config.update_config(
                key="key",
                value="value",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.update_config(key, value=value, request_options=request_options)
        return _response.data

    async def execute_config_action(
        self, key: str, *, action: ActionType, request_options: typing.Optional[RequestOptions] = None
    ) -> ApiResponseConfigActionResponse:
        """
        POST /admin/v1/config/{key}/action

        Parameters
        ----------
        key : str
            Configuration key

        action : ActionType

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ApiResponseConfigActionResponse
            Action result

        Examples
        --------
        import asyncio

        from fern import ActionType, AsyncFernApi

        client = AsyncFernApi(
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.config.execute_config_action(
                key="key",
                action=ActionType.GENERATE_TOKEN,
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.execute_config_action(key, action=action, request_options=request_options)
        return _response.data

    async def execute_and_save_config_action(
        self, key: str, *, action: ActionType, request_options: typing.Optional[RequestOptions] = None
    ) -> ApiResponseExecuteAndSaveResponse:
        """
        POST /admin/v1/config/{key}/execute-and-save

        Parameters
        ----------
        key : str
            Configuration key

        action : ActionType

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ApiResponseExecuteAndSaveResponse
            Action executed and value saved

        Examples
        --------
        import asyncio

        from fern import ActionType, AsyncFernApi

        client = AsyncFernApi(
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.config.execute_and_save_config_action(
                key="key",
                action=ActionType.GENERATE_TOKEN,
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.execute_and_save_config_action(
            key, action=action, request_options=request_options
        )
        return _response.data

    async def get_config_history(
        self, key: str, *, limit: typing.Optional[int] = None, request_options: typing.Optional[RequestOptions] = None
    ) -> ApiResponseVecConfigHistoryResponse:
        """
        Parameters
        ----------
        key : str
            Configuration key

        limit : typing.Optional[int]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ApiResponseVecConfigHistoryResponse
            Configuration history

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.config.get_config_history(
                key="key",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_config_history(key, limit=limit, request_options=request_options)
        return _response.data
