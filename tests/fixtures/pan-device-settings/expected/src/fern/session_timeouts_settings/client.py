

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.session_timeouts import SessionTimeouts
from .raw_client import AsyncRawSessionTimeoutsSettingsClient, RawSessionTimeoutsSettingsClient


OMIT = typing.cast(typing.Any, ...)


class SessionTimeoutsSettingsClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawSessionTimeoutsSettingsClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawSessionTimeoutsSettingsClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawSessionTimeoutsSettingsClient
        """
        return self._raw_client

    def list_session_timeouts_settings(
        self,
        *,
        folder: typing.Optional[str] = None,
        snippet: typing.Optional[str] = None,
        device: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> typing.List[SessionTimeouts]:
        """
        Retrieve a list of session timeouts settings.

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
        typing.List[SessionTimeouts]
            OK

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.session_timeouts_settings.list_session_timeouts_settings()
        """
        _response = self._raw_client.list_session_timeouts_settings(
            folder=folder, snippet=snippet, device=device, request_options=request_options
        )
        return _response.data

    def create_session_timeouts_settings(
        self, *, request: SessionTimeouts, request_options: typing.Optional[RequestOptions] = None
    ) -> SessionTimeouts:
        """
        Create new session timeouts settings.

        Parameters
        ----------
        request : SessionTimeouts

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        SessionTimeouts
            Created

        Examples
        --------
        from fern import FernApi, SessionTimeoutsFolder

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.session_timeouts_settings.create_session_timeouts_settings(
            request=SessionTimeoutsFolder(
                folder="My Folder",
            ),
        )
        """
        _response = self._raw_client.create_session_timeouts_settings(request=request, request_options=request_options)
        return _response.data

    def get_session_timeouts_settings_by_id(
        self, id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> SessionTimeouts:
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
        SessionTimeouts
            OK

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.session_timeouts_settings.get_session_timeouts_settings_by_id(
            id="123e4567-e89b-12d3-a456-426655440000",
        )
        """
        _response = self._raw_client.get_session_timeouts_settings_by_id(id, request_options=request_options)
        return _response.data

    def update_session_timeouts_settings_by_id(
        self, id: str, *, request: SessionTimeouts, request_options: typing.Optional[RequestOptions] = None
    ) -> SessionTimeouts:
        """
        Update the session settings.

        Parameters
        ----------
        id : str
            The UUID of the configuration resource

        request : SessionTimeouts

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        SessionTimeouts
            OK

        Examples
        --------
        from fern import FernApi, SessionTimeoutsFolder

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.session_timeouts_settings.update_session_timeouts_settings_by_id(
            id="123e4567-e89b-12d3-a456-426655440000",
            request=SessionTimeoutsFolder(
                folder="My Folder",
            ),
        )
        """
        _response = self._raw_client.update_session_timeouts_settings_by_id(
            id, request=request, request_options=request_options
        )
        return _response.data

    def delete_session_timeouts_settings_by_id(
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
        client.session_timeouts_settings.delete_session_timeouts_settings_by_id(
            id="123e4567-e89b-12d3-a456-426655440000",
        )
        """
        _response = self._raw_client.delete_session_timeouts_settings_by_id(id, request_options=request_options)
        return _response.data


class AsyncSessionTimeoutsSettingsClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawSessionTimeoutsSettingsClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawSessionTimeoutsSettingsClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawSessionTimeoutsSettingsClient
        """
        return self._raw_client

    async def list_session_timeouts_settings(
        self,
        *,
        folder: typing.Optional[str] = None,
        snippet: typing.Optional[str] = None,
        device: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> typing.List[SessionTimeouts]:
        """
        Retrieve a list of session timeouts settings.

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
        typing.List[SessionTimeouts]
            OK

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.session_timeouts_settings.list_session_timeouts_settings()


        asyncio.run(main())
        """
        _response = await self._raw_client.list_session_timeouts_settings(
            folder=folder, snippet=snippet, device=device, request_options=request_options
        )
        return _response.data

    async def create_session_timeouts_settings(
        self, *, request: SessionTimeouts, request_options: typing.Optional[RequestOptions] = None
    ) -> SessionTimeouts:
        """
        Create new session timeouts settings.

        Parameters
        ----------
        request : SessionTimeouts

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        SessionTimeouts
            Created

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi, SessionTimeoutsFolder

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.session_timeouts_settings.create_session_timeouts_settings(
                request=SessionTimeoutsFolder(
                    folder="My Folder",
                ),
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.create_session_timeouts_settings(
            request=request, request_options=request_options
        )
        return _response.data

    async def get_session_timeouts_settings_by_id(
        self, id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> SessionTimeouts:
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
        SessionTimeouts
            OK

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.session_timeouts_settings.get_session_timeouts_settings_by_id(
                id="123e4567-e89b-12d3-a456-426655440000",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_session_timeouts_settings_by_id(id, request_options=request_options)
        return _response.data

    async def update_session_timeouts_settings_by_id(
        self, id: str, *, request: SessionTimeouts, request_options: typing.Optional[RequestOptions] = None
    ) -> SessionTimeouts:
        """
        Update the session settings.

        Parameters
        ----------
        id : str
            The UUID of the configuration resource

        request : SessionTimeouts

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        SessionTimeouts
            OK

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi, SessionTimeoutsFolder

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.session_timeouts_settings.update_session_timeouts_settings_by_id(
                id="123e4567-e89b-12d3-a456-426655440000",
                request=SessionTimeoutsFolder(
                    folder="My Folder",
                ),
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.update_session_timeouts_settings_by_id(
            id, request=request, request_options=request_options
        )
        return _response.data

    async def delete_session_timeouts_settings_by_id(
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
            await client.session_timeouts_settings.delete_session_timeouts_settings_by_id(
                id="123e4567-e89b-12d3-a456-426655440000",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.delete_session_timeouts_settings_by_id(id, request_options=request_options)
        return _response.data
