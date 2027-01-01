

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.session_settings import SessionSettings
from .raw_client import AsyncRawSessionSettingsClient, RawSessionSettingsClient


OMIT = typing.cast(typing.Any, ...)


class SessionSettingsClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawSessionSettingsClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawSessionSettingsClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawSessionSettingsClient
        """
        return self._raw_client

    def list_session_settings(
        self,
        *,
        folder: typing.Optional[str] = None,
        snippet: typing.Optional[str] = None,
        device: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> typing.List[SessionSettings]:
        """
        Retrieve a list of session settings.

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
        typing.List[SessionSettings]
            OK

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.session_settings.list_session_settings()
        """
        _response = self._raw_client.list_session_settings(
            folder=folder, snippet=snippet, device=device, request_options=request_options
        )
        return _response.data

    def create_session_settings(
        self, *, request: SessionSettings, request_options: typing.Optional[RequestOptions] = None
    ) -> SessionSettings:
        """
        Create new session settings.

        Parameters
        ----------
        request : SessionSettings

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        SessionSettings
            Created

        Examples
        --------
        from fern import FernApi, SessionSettingsFolder

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.session_settings.create_session_settings(
            request=SessionSettingsFolder(
                folder="My Folder",
            ),
        )
        """
        _response = self._raw_client.create_session_settings(request=request, request_options=request_options)
        return _response.data

    def get_session_settings_by_id(
        self, id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> SessionSettings:
        """
        Retrieve existing session settings.

        Parameters
        ----------
        id : str
            The UUID of the configuration resource

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        SessionSettings
            OK

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.session_settings.get_session_settings_by_id(
            id="123e4567-e89b-12d3-a456-426655440000",
        )
        """
        _response = self._raw_client.get_session_settings_by_id(id, request_options=request_options)
        return _response.data

    def update_session_settings_by_id(
        self, id: str, *, request: SessionSettings, request_options: typing.Optional[RequestOptions] = None
    ) -> SessionSettings:
        """
        Update the session settings.

        Parameters
        ----------
        id : str
            The UUID of the configuration resource

        request : SessionSettings

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        SessionSettings
            OK

        Examples
        --------
        from fern import FernApi, SessionSettingsFolder

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.session_settings.update_session_settings_by_id(
            id="123e4567-e89b-12d3-a456-426655440000",
            request=SessionSettingsFolder(
                folder="My Folder",
            ),
        )
        """
        _response = self._raw_client.update_session_settings_by_id(id, request=request, request_options=request_options)
        return _response.data

    def delete_session_settings_by_id(
        self, id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> None:
        """
        Delete the session settings.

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
        client.session_settings.delete_session_settings_by_id(
            id="123e4567-e89b-12d3-a456-426655440000",
        )
        """
        _response = self._raw_client.delete_session_settings_by_id(id, request_options=request_options)
        return _response.data


class AsyncSessionSettingsClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawSessionSettingsClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawSessionSettingsClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawSessionSettingsClient
        """
        return self._raw_client

    async def list_session_settings(
        self,
        *,
        folder: typing.Optional[str] = None,
        snippet: typing.Optional[str] = None,
        device: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> typing.List[SessionSettings]:
        """
        Retrieve a list of session settings.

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
        typing.List[SessionSettings]
            OK

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.session_settings.list_session_settings()


        asyncio.run(main())
        """
        _response = await self._raw_client.list_session_settings(
            folder=folder, snippet=snippet, device=device, request_options=request_options
        )
        return _response.data

    async def create_session_settings(
        self, *, request: SessionSettings, request_options: typing.Optional[RequestOptions] = None
    ) -> SessionSettings:
        """
        Create new session settings.

        Parameters
        ----------
        request : SessionSettings

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        SessionSettings
            Created

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi, SessionSettingsFolder

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.session_settings.create_session_settings(
                request=SessionSettingsFolder(
                    folder="My Folder",
                ),
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.create_session_settings(request=request, request_options=request_options)
        return _response.data

    async def get_session_settings_by_id(
        self, id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> SessionSettings:
        """
        Retrieve existing session settings.

        Parameters
        ----------
        id : str
            The UUID of the configuration resource

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        SessionSettings
            OK

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.session_settings.get_session_settings_by_id(
                id="123e4567-e89b-12d3-a456-426655440000",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_session_settings_by_id(id, request_options=request_options)
        return _response.data

    async def update_session_settings_by_id(
        self, id: str, *, request: SessionSettings, request_options: typing.Optional[RequestOptions] = None
    ) -> SessionSettings:
        """
        Update the session settings.

        Parameters
        ----------
        id : str
            The UUID of the configuration resource

        request : SessionSettings

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        SessionSettings
            OK

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi, SessionSettingsFolder

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.session_settings.update_session_settings_by_id(
                id="123e4567-e89b-12d3-a456-426655440000",
                request=SessionSettingsFolder(
                    folder="My Folder",
                ),
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.update_session_settings_by_id(
            id, request=request, request_options=request_options
        )
        return _response.data

    async def delete_session_settings_by_id(
        self, id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> None:
        """
        Delete the session settings.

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
            await client.session_settings.delete_session_settings_by_id(
                id="123e4567-e89b-12d3-a456-426655440000",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.delete_session_settings_by_id(id, request_options=request_options)
        return _response.data
