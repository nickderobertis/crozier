

import datetime as dt
import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.bulk_instance_settings_response import BulkInstanceSettingsResponse
from ..types.instance_setting import InstanceSetting
from ..types.instance_settings_response import InstanceSettingsResponse
from ..types.logging_config import LoggingConfig
from .raw_client import AsyncRawInstanceSettingsClient, RawInstanceSettingsClient


OMIT = typing.cast(typing.Any, ...)


class InstanceSettingsClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawInstanceSettingsClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawInstanceSettingsClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawInstanceSettingsClient
        """
        return self._raw_client

    def get_logging_config(self, *, request_options: typing.Optional[RequestOptions] = None) -> LoggingConfig:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        LoggingConfig
            Logging configuration

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.instance_settings.get_logging_config()
        """
        _response = self._raw_client.get_logging_config(request_options=request_options)
        return _response.data

    def set_logging_config(self, *, filter: str, request_options: typing.Optional[RequestOptions] = None) -> None:
        """
        Parameters
        ----------
        filter : str
            Environment filter string (e.g. 'info,didhub_backend=debug')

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
        client.instance_settings.set_logging_config(
            filter="filter",
        )
        """
        _response = self._raw_client.set_logging_config(filter=filter, request_options=request_options)
        return _response.data

    def list_instance_settings(
        self,
        *,
        keys: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> InstanceSettingsResponse:
        """
        Get all settings or filter by specific keys using query parameter

        Parameters
        ----------
        keys : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            Optional array of setting keys to filter by

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        InstanceSettingsResponse
            Instance settings list

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.instance_settings.list_instance_settings()
        """
        _response = self._raw_client.list_instance_settings(keys=keys, request_options=request_options)
        return _response.data

    def bulk_set_instance_settings(
        self, *, items: typing.Sequence[InstanceSetting], request_options: typing.Optional[RequestOptions] = None
    ) -> InstanceSettingsResponse:
        """
        Parameters
        ----------
        items : typing.Sequence[InstanceSetting]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        InstanceSettingsResponse
            Updated settings

        Examples
        --------
        from fern import FernApi, InstanceSetting

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.instance_settings.bulk_set_instance_settings(
            items=[
                InstanceSetting(
                    key="key",
                    value="value",
                )
            ],
        )
        """
        _response = self._raw_client.bulk_set_instance_settings(items=items, request_options=request_options)
        return _response.data

    def get_instance_setting(
        self, key: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> InstanceSetting:
        """
        Parameters
        ----------
        key : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        InstanceSetting
            Instance setting value

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.instance_settings.get_instance_setting(
            key="key",
        )
        """
        _response = self._raw_client.get_instance_setting(key, request_options=request_options)
        return _response.data

    def set_instance_setting(
        self,
        key_: str,
        *,
        key: str,
        value: str,
        updated_at: typing.Optional[dt.datetime] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> InstanceSetting:
        """
        Parameters
        ----------
        key_ : str

        key : str

        value : str

        updated_at : typing.Optional[dt.datetime]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        InstanceSetting
            Updated instance setting

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.instance_settings.set_instance_setting(
            key_="key",
            key="key",
            value="value",
        )
        """
        _response = self._raw_client.set_instance_setting(
            key_, key=key, value=value, updated_at=updated_at, request_options=request_options
        )
        return _response.data

    def delete_instance_setting(self, key: str, *, request_options: typing.Optional[RequestOptions] = None) -> None:
        """
        Parameters
        ----------
        key : str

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
        client.instance_settings.delete_instance_setting(
            key="key",
        )
        """
        _response = self._raw_client.delete_instance_setting(key, request_options=request_options)
        return _response.data

    def bulk_get_instance_settings(
        self, *, keys: typing.Sequence[str], request_options: typing.Optional[RequestOptions] = None
    ) -> BulkInstanceSettingsResponse:
        """
        Parameters
        ----------
        keys : typing.Sequence[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        BulkInstanceSettingsResponse
            Requested instance settings

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.instance_settings.bulk_get_instance_settings(
            keys=["keys"],
        )
        """
        _response = self._raw_client.bulk_get_instance_settings(keys=keys, request_options=request_options)
        return _response.data


class AsyncInstanceSettingsClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawInstanceSettingsClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawInstanceSettingsClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawInstanceSettingsClient
        """
        return self._raw_client

    async def get_logging_config(self, *, request_options: typing.Optional[RequestOptions] = None) -> LoggingConfig:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        LoggingConfig
            Logging configuration

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.instance_settings.get_logging_config()


        asyncio.run(main())
        """
        _response = await self._raw_client.get_logging_config(request_options=request_options)
        return _response.data

    async def set_logging_config(self, *, filter: str, request_options: typing.Optional[RequestOptions] = None) -> None:
        """
        Parameters
        ----------
        filter : str
            Environment filter string (e.g. 'info,didhub_backend=debug')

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
            await client.instance_settings.set_logging_config(
                filter="filter",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.set_logging_config(filter=filter, request_options=request_options)
        return _response.data

    async def list_instance_settings(
        self,
        *,
        keys: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> InstanceSettingsResponse:
        """
        Get all settings or filter by specific keys using query parameter

        Parameters
        ----------
        keys : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            Optional array of setting keys to filter by

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        InstanceSettingsResponse
            Instance settings list

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.instance_settings.list_instance_settings()


        asyncio.run(main())
        """
        _response = await self._raw_client.list_instance_settings(keys=keys, request_options=request_options)
        return _response.data

    async def bulk_set_instance_settings(
        self, *, items: typing.Sequence[InstanceSetting], request_options: typing.Optional[RequestOptions] = None
    ) -> InstanceSettingsResponse:
        """
        Parameters
        ----------
        items : typing.Sequence[InstanceSetting]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        InstanceSettingsResponse
            Updated settings

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi, InstanceSetting

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.instance_settings.bulk_set_instance_settings(
                items=[
                    InstanceSetting(
                        key="key",
                        value="value",
                    )
                ],
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.bulk_set_instance_settings(items=items, request_options=request_options)
        return _response.data

    async def get_instance_setting(
        self, key: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> InstanceSetting:
        """
        Parameters
        ----------
        key : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        InstanceSetting
            Instance setting value

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.instance_settings.get_instance_setting(
                key="key",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_instance_setting(key, request_options=request_options)
        return _response.data

    async def set_instance_setting(
        self,
        key_: str,
        *,
        key: str,
        value: str,
        updated_at: typing.Optional[dt.datetime] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> InstanceSetting:
        """
        Parameters
        ----------
        key_ : str

        key : str

        value : str

        updated_at : typing.Optional[dt.datetime]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        InstanceSetting
            Updated instance setting

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.instance_settings.set_instance_setting(
                key_="key",
                key="key",
                value="value",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.set_instance_setting(
            key_, key=key, value=value, updated_at=updated_at, request_options=request_options
        )
        return _response.data

    async def delete_instance_setting(
        self, key: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> None:
        """
        Parameters
        ----------
        key : str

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
            await client.instance_settings.delete_instance_setting(
                key="key",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.delete_instance_setting(key, request_options=request_options)
        return _response.data

    async def bulk_get_instance_settings(
        self, *, keys: typing.Sequence[str], request_options: typing.Optional[RequestOptions] = None
    ) -> BulkInstanceSettingsResponse:
        """
        Parameters
        ----------
        keys : typing.Sequence[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        BulkInstanceSettingsResponse
            Requested instance settings

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.instance_settings.bulk_get_instance_settings(
                keys=["keys"],
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.bulk_get_instance_settings(keys=keys, request_options=request_options)
        return _response.data
