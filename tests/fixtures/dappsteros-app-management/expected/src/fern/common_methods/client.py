

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.base_response import BaseResponse
from ..types.info import Info
from .raw_client import AsyncRawCommonMethodsClient, RawCommonMethodsClient
from .types.convert_request_type import ConvertRequestType
from .types.convert_response import ConvertResponse
from .types.get_global_setting_response import GetGlobalSettingResponse
from .types.get_global_settings_response import GetGlobalSettingsResponse
from .types.update_global_setting_response import UpdateGlobalSettingResponse


OMIT = typing.cast(typing.Any, ...)


class CommonMethodsClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawCommonMethodsClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawCommonMethodsClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawCommonMethodsClient
        """
        return self._raw_client

    def info(self, *, request_options: typing.Optional[RequestOptions] = None) -> Info:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Info
            OK

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
        )
        client.common_methods.info()
        """
        _response = self._raw_client.info(request_options=request_options)
        return _response.data

    def convert(
        self,
        *,
        request: typing.Dict[str, typing.Any],
        type: typing.Optional[ConvertRequestType] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> ConvertResponse:
        """
        Parameters
        ----------
        request : typing.Dict[str, typing.Any]

        type : typing.Optional[ConvertRequestType]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ConvertResponse
            OK

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
        )
        client.common_methods.convert(
            request={"key": "value"},
        )
        """
        _response = self._raw_client.convert(request=request, type=type, request_options=request_options)
        return _response.data

    def get_global_settings(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> GetGlobalSettingsResponse:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        GetGlobalSettingsResponse
            OK

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
        )
        client.common_methods.get_global_settings()
        """
        _response = self._raw_client.get_global_settings(request_options=request_options)
        return _response.data

    def get_global_setting(
        self, key: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> GetGlobalSettingResponse:
        """
        Parameters
        ----------
        key : str
            Key of the global setting

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        GetGlobalSettingResponse
            OK

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
        )
        client.common_methods.get_global_setting(
            key="OPENAI_API_KEY",
        )
        """
        _response = self._raw_client.get_global_setting(key, request_options=request_options)
        return _response.data

    def update_global_setting(
        self,
        key_: str,
        *,
        value: str,
        key: typing.Optional[str] = OMIT,
        description: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> UpdateGlobalSettingResponse:
        """
        Parameters
        ----------
        key_ : str
            Key of the global setting

        value : str
            value of the setting

        key : typing.Optional[str]
            key of the setting

        description : typing.Optional[str]
            description of the setting

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        UpdateGlobalSettingResponse
            OK

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
        )
        client.common_methods.update_global_setting(
            key_="OPENAI_API_KEY",
            value="sk-xxxxxxx",
        )
        """
        _response = self._raw_client.update_global_setting(
            key_, value=value, key=key, description=description, request_options=request_options
        )
        return _response.data

    def delete_global_setting(
        self, key: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> BaseResponse:
        """
        Parameters
        ----------
        key : str
            Key of the global setting

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        BaseResponse
            OK

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
        )
        client.common_methods.delete_global_setting(
            key="OPENAI_API_KEY",
        )
        """
        _response = self._raw_client.delete_global_setting(key, request_options=request_options)
        return _response.data


class AsyncCommonMethodsClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawCommonMethodsClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawCommonMethodsClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawCommonMethodsClient
        """
        return self._raw_client

    async def info(self, *, request_options: typing.Optional[RequestOptions] = None) -> Info:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Info
            OK

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.common_methods.info()


        asyncio.run(main())
        """
        _response = await self._raw_client.info(request_options=request_options)
        return _response.data

    async def convert(
        self,
        *,
        request: typing.Dict[str, typing.Any],
        type: typing.Optional[ConvertRequestType] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> ConvertResponse:
        """
        Parameters
        ----------
        request : typing.Dict[str, typing.Any]

        type : typing.Optional[ConvertRequestType]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ConvertResponse
            OK

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.common_methods.convert(
                request={"key": "value"},
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.convert(request=request, type=type, request_options=request_options)
        return _response.data

    async def get_global_settings(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> GetGlobalSettingsResponse:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        GetGlobalSettingsResponse
            OK

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.common_methods.get_global_settings()


        asyncio.run(main())
        """
        _response = await self._raw_client.get_global_settings(request_options=request_options)
        return _response.data

    async def get_global_setting(
        self, key: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> GetGlobalSettingResponse:
        """
        Parameters
        ----------
        key : str
            Key of the global setting

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        GetGlobalSettingResponse
            OK

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.common_methods.get_global_setting(
                key="OPENAI_API_KEY",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_global_setting(key, request_options=request_options)
        return _response.data

    async def update_global_setting(
        self,
        key_: str,
        *,
        value: str,
        key: typing.Optional[str] = OMIT,
        description: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> UpdateGlobalSettingResponse:
        """
        Parameters
        ----------
        key_ : str
            Key of the global setting

        value : str
            value of the setting

        key : typing.Optional[str]
            key of the setting

        description : typing.Optional[str]
            description of the setting

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        UpdateGlobalSettingResponse
            OK

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.common_methods.update_global_setting(
                key_="OPENAI_API_KEY",
                value="sk-xxxxxxx",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.update_global_setting(
            key_, value=value, key=key, description=description, request_options=request_options
        )
        return _response.data

    async def delete_global_setting(
        self, key: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> BaseResponse:
        """
        Parameters
        ----------
        key : str
            Key of the global setting

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        BaseResponse
            OK

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.common_methods.delete_global_setting(
                key="OPENAI_API_KEY",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.delete_global_setting(key, request_options=request_options)
        return _response.data
