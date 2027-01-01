

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.tcp_settings import TcpSettings
from .raw_client import AsyncRawTcpSettingsClient, RawTcpSettingsClient


OMIT = typing.cast(typing.Any, ...)


class TcpSettingsClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawTcpSettingsClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawTcpSettingsClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawTcpSettingsClient
        """
        return self._raw_client

    def list_tcp_settings(
        self,
        *,
        folder: typing.Optional[str] = None,
        snippet: typing.Optional[str] = None,
        device: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> typing.List[TcpSettings]:
        """
        Retrieve a list of TCP settings.

        Parameters
        ----------
        folder : typing.Optional[str]
            The folder in which the resource is defined

        snippet : typing.Optional[str]
            The snippet in which the resource is defined

        device : typing.Optional[str]
            The device in which the resource is defined

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[TcpSettings]
            OK

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.tcp_settings.list_tcp_settings()
        """
        _response = self._raw_client.list_tcp_settings(
            folder=folder, snippet=snippet, device=device, request_options=request_options
        )
        return _response.data

    def create_tcp_settings(
        self, *, request: TcpSettings, request_options: typing.Optional[RequestOptions] = None
    ) -> TcpSettings:
        """
        Create new TCP settings.

        Parameters
        ----------
        request : TcpSettings

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        TcpSettings
            Created

        Examples
        --------
        from fern import FernApi, TcpSettingsFolder

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.tcp_settings.create_tcp_settings(
            request=TcpSettingsFolder(
                folder="My Folder",
            ),
        )
        """
        _response = self._raw_client.create_tcp_settings(request=request, request_options=request_options)
        return _response.data

    def get_tcp_settings_by_id(
        self, id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> TcpSettings:
        """
        Retrieve existing TCP settings.

        Parameters
        ----------
        id : str
            The UUID of the configuration resource

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        TcpSettings
            OK

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.tcp_settings.get_tcp_settings_by_id(
            id="123e4567-e89b-12d3-a456-426655440000",
        )
        """
        _response = self._raw_client.get_tcp_settings_by_id(id, request_options=request_options)
        return _response.data

    def update_tcp_settings_by_id(
        self, id: str, *, request: TcpSettings, request_options: typing.Optional[RequestOptions] = None
    ) -> TcpSettings:
        """
        Update the TCP settings.

        Parameters
        ----------
        id : str
            The UUID of the configuration resource

        request : TcpSettings

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        TcpSettings
            OK

        Examples
        --------
        from fern import FernApi, TcpSettingsFolder

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.tcp_settings.update_tcp_settings_by_id(
            id="123e4567-e89b-12d3-a456-426655440000",
            request=TcpSettingsFolder(
                folder="My Folder",
            ),
        )
        """
        _response = self._raw_client.update_tcp_settings_by_id(id, request=request, request_options=request_options)
        return _response.data

    def delete_tcp_settings_by_id(self, id: str, *, request_options: typing.Optional[RequestOptions] = None) -> None:
        """
        Delete the TCP settings.

        Parameters
        ----------
        id : str
            The UUID of the configuration resource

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
        client.tcp_settings.delete_tcp_settings_by_id(
            id="123e4567-e89b-12d3-a456-426655440000",
        )
        """
        _response = self._raw_client.delete_tcp_settings_by_id(id, request_options=request_options)
        return _response.data


class AsyncTcpSettingsClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawTcpSettingsClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawTcpSettingsClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawTcpSettingsClient
        """
        return self._raw_client

    async def list_tcp_settings(
        self,
        *,
        folder: typing.Optional[str] = None,
        snippet: typing.Optional[str] = None,
        device: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> typing.List[TcpSettings]:
        """
        Retrieve a list of TCP settings.

        Parameters
        ----------
        folder : typing.Optional[str]
            The folder in which the resource is defined

        snippet : typing.Optional[str]
            The snippet in which the resource is defined

        device : typing.Optional[str]
            The device in which the resource is defined

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[TcpSettings]
            OK

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.tcp_settings.list_tcp_settings()


        asyncio.run(main())
        """
        _response = await self._raw_client.list_tcp_settings(
            folder=folder, snippet=snippet, device=device, request_options=request_options
        )
        return _response.data

    async def create_tcp_settings(
        self, *, request: TcpSettings, request_options: typing.Optional[RequestOptions] = None
    ) -> TcpSettings:
        """
        Create new TCP settings.

        Parameters
        ----------
        request : TcpSettings

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        TcpSettings
            Created

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi, TcpSettingsFolder

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.tcp_settings.create_tcp_settings(
                request=TcpSettingsFolder(
                    folder="My Folder",
                ),
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.create_tcp_settings(request=request, request_options=request_options)
        return _response.data

    async def get_tcp_settings_by_id(
        self, id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> TcpSettings:
        """
        Retrieve existing TCP settings.

        Parameters
        ----------
        id : str
            The UUID of the configuration resource

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        TcpSettings
            OK

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.tcp_settings.get_tcp_settings_by_id(
                id="123e4567-e89b-12d3-a456-426655440000",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_tcp_settings_by_id(id, request_options=request_options)
        return _response.data

    async def update_tcp_settings_by_id(
        self, id: str, *, request: TcpSettings, request_options: typing.Optional[RequestOptions] = None
    ) -> TcpSettings:
        """
        Update the TCP settings.

        Parameters
        ----------
        id : str
            The UUID of the configuration resource

        request : TcpSettings

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        TcpSettings
            OK

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi, TcpSettingsFolder

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.tcp_settings.update_tcp_settings_by_id(
                id="123e4567-e89b-12d3-a456-426655440000",
                request=TcpSettingsFolder(
                    folder="My Folder",
                ),
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.update_tcp_settings_by_id(
            id, request=request, request_options=request_options
        )
        return _response.data

    async def delete_tcp_settings_by_id(
        self, id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> None:
        """
        Delete the TCP settings.

        Parameters
        ----------
        id : str
            The UUID of the configuration resource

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
            await client.tcp_settings.delete_tcp_settings_by_id(
                id="123e4567-e89b-12d3-a456-426655440000",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.delete_tcp_settings_by_id(id, request_options=request_options)
        return _response.data
