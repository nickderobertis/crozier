

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.setting import Setting
from ..types.settings import Settings
from ..types.settings_success import SettingsSuccess
from .raw_client import AsyncRawSettingsClient, RawSettingsClient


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

    def get_settings(self, *, request_options: typing.Optional[RequestOptions] = None) -> Settings:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Settings
            All settings

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            webhook_secret="YOUR_WEBHOOK_SECRET",
            token="YOUR_TOKEN",
        )
        client.settings.get_settings()
        """
        _response = self._raw_client.get_settings(request_options=request_options)
        return _response.data

    def put_settings(
        self, *, request: Settings, request_options: typing.Optional[RequestOptions] = None
    ) -> SettingsSuccess:
        """
        Parameters
        ----------
        request : Settings

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        SettingsSuccess
            Settings updated

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            webhook_secret="YOUR_WEBHOOK_SECRET",
            token="YOUR_TOKEN",
        )
        client.settings.put_settings(
            request={"key": "value"},
        )
        """
        _response = self._raw_client.put_settings(request=request, request_options=request_options)
        return _response.data

    def get_settings_by_key(self, key: str, *, request_options: typing.Optional[RequestOptions] = None) -> Setting:
        """
        Parameters
        ----------
        key : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Setting
            Setting

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            webhook_secret="YOUR_WEBHOOK_SECRET",
            token="YOUR_TOKEN",
        )
        client.settings.get_settings_by_key(
            key="key",
        )
        """
        _response = self._raw_client.get_settings_by_key(key, request_options=request_options)
        return _response.data

    def put_settings_by_key(
        self, key: str, *, value: str, request_options: typing.Optional[RequestOptions] = None
    ) -> Setting:
        """
        Parameters
        ----------
        key : str

        value : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Setting
            Updated setting

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            webhook_secret="YOUR_WEBHOOK_SECRET",
            token="YOUR_TOKEN",
        )
        client.settings.put_settings_by_key(
            key="key",
            value="value",
        )
        """
        _response = self._raw_client.put_settings_by_key(key, value=value, request_options=request_options)
        return _response.data

    def delete_settings_by_key(
        self, key: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> SettingsSuccess:
        """
        Parameters
        ----------
        key : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        SettingsSuccess
            Setting deleted

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            webhook_secret="YOUR_WEBHOOK_SECRET",
            token="YOUR_TOKEN",
        )
        client.settings.delete_settings_by_key(
            key="key",
        )
        """
        _response = self._raw_client.delete_settings_by_key(key, request_options=request_options)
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

    async def get_settings(self, *, request_options: typing.Optional[RequestOptions] = None) -> Settings:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Settings
            All settings

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            webhook_secret="YOUR_WEBHOOK_SECRET",
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.settings.get_settings()


        asyncio.run(main())
        """
        _response = await self._raw_client.get_settings(request_options=request_options)
        return _response.data

    async def put_settings(
        self, *, request: Settings, request_options: typing.Optional[RequestOptions] = None
    ) -> SettingsSuccess:
        """
        Parameters
        ----------
        request : Settings

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        SettingsSuccess
            Settings updated

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            webhook_secret="YOUR_WEBHOOK_SECRET",
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.settings.put_settings(
                request={"key": "value"},
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.put_settings(request=request, request_options=request_options)
        return _response.data

    async def get_settings_by_key(
        self, key: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> Setting:
        """
        Parameters
        ----------
        key : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Setting
            Setting

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            webhook_secret="YOUR_WEBHOOK_SECRET",
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.settings.get_settings_by_key(
                key="key",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_settings_by_key(key, request_options=request_options)
        return _response.data

    async def put_settings_by_key(
        self, key: str, *, value: str, request_options: typing.Optional[RequestOptions] = None
    ) -> Setting:
        """
        Parameters
        ----------
        key : str

        value : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Setting
            Updated setting

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            webhook_secret="YOUR_WEBHOOK_SECRET",
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.settings.put_settings_by_key(
                key="key",
                value="value",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.put_settings_by_key(key, value=value, request_options=request_options)
        return _response.data

    async def delete_settings_by_key(
        self, key: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> SettingsSuccess:
        """
        Parameters
        ----------
        key : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        SettingsSuccess
            Setting deleted

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            webhook_secret="YOUR_WEBHOOK_SECRET",
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.settings.delete_settings_by_key(
                key="key",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.delete_settings_by_key(key, request_options=request_options)
        return _response.data
