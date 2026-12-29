

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.session_create_response_dto import SessionCreateResponseDto
from ..types.session_response_dto import SessionResponseDto
from .raw_client import AsyncRawSessionsClient, RawSessionsClient


OMIT = typing.cast(typing.Any, ...)


class SessionsClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawSessionsClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawSessionsClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawSessionsClient
        """
        return self._raw_client

    def get_sessions(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.List[SessionResponseDto]:
        """
        Retrieve a list of sessions for the user.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[SessionResponseDto]


        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )
        client.sessions.get_sessions()
        """
        _response = self._raw_client.get_sessions(request_options=request_options)
        return _response.data

    def create_session(
        self,
        *,
        device_os: typing.Optional[str] = OMIT,
        device_type: typing.Optional[str] = OMIT,
        duration: typing.Optional[int] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> SessionCreateResponseDto:
        """
        Create a session as a child to the current session. This endpoint is used for casting.

        Parameters
        ----------
        device_os : typing.Optional[str]
            Device OS

        device_type : typing.Optional[str]
            Device type

        duration : typing.Optional[int]
            Session duration in seconds

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        SessionCreateResponseDto


        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )
        client.sessions.create_session()
        """
        _response = self._raw_client.create_session(
            device_os=device_os, device_type=device_type, duration=duration, request_options=request_options
        )
        return _response.data

    def delete_all_sessions(self, *, request_options: typing.Optional[RequestOptions] = None) -> None:
        """
        Delete all sessions for the user. This will not delete the current session.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )
        client.sessions.delete_all_sessions()
        """
        _response = self._raw_client.delete_all_sessions(request_options=request_options)
        return _response.data

    def update_session(
        self,
        id: str,
        *,
        is_pending_sync_reset: typing.Optional[bool] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> SessionResponseDto:
        """
        Update a specific session identified by id.

        Parameters
        ----------
        id : str

        is_pending_sync_reset : typing.Optional[bool]
            Reset pending sync state

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        SessionResponseDto


        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )
        client.sessions.update_session(
            id="id",
        )
        """
        _response = self._raw_client.update_session(
            id, is_pending_sync_reset=is_pending_sync_reset, request_options=request_options
        )
        return _response.data

    def delete_session(self, id: str, *, request_options: typing.Optional[RequestOptions] = None) -> None:
        """
        Delete a specific session by id.

        Parameters
        ----------
        id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )
        client.sessions.delete_session(
            id="id",
        )
        """
        _response = self._raw_client.delete_session(id, request_options=request_options)
        return _response.data

    def lock_session(self, id: str, *, request_options: typing.Optional[RequestOptions] = None) -> None:
        """
        Lock a specific session by id.

        Parameters
        ----------
        id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )
        client.sessions.lock_session(
            id="id",
        )
        """
        _response = self._raw_client.lock_session(id, request_options=request_options)
        return _response.data


class AsyncSessionsClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawSessionsClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawSessionsClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawSessionsClient
        """
        return self._raw_client

    async def get_sessions(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.List[SessionResponseDto]:
        """
        Retrieve a list of sessions for the user.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[SessionResponseDto]


        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.sessions.get_sessions()


        asyncio.run(main())
        """
        _response = await self._raw_client.get_sessions(request_options=request_options)
        return _response.data

    async def create_session(
        self,
        *,
        device_os: typing.Optional[str] = OMIT,
        device_type: typing.Optional[str] = OMIT,
        duration: typing.Optional[int] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> SessionCreateResponseDto:
        """
        Create a session as a child to the current session. This endpoint is used for casting.

        Parameters
        ----------
        device_os : typing.Optional[str]
            Device OS

        device_type : typing.Optional[str]
            Device type

        duration : typing.Optional[int]
            Session duration in seconds

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        SessionCreateResponseDto


        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.sessions.create_session()


        asyncio.run(main())
        """
        _response = await self._raw_client.create_session(
            device_os=device_os, device_type=device_type, duration=duration, request_options=request_options
        )
        return _response.data

    async def delete_all_sessions(self, *, request_options: typing.Optional[RequestOptions] = None) -> None:
        """
        Delete all sessions for the user. This will not delete the current session.

        Parameters
        ----------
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
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.sessions.delete_all_sessions()


        asyncio.run(main())
        """
        _response = await self._raw_client.delete_all_sessions(request_options=request_options)
        return _response.data

    async def update_session(
        self,
        id: str,
        *,
        is_pending_sync_reset: typing.Optional[bool] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> SessionResponseDto:
        """
        Update a specific session identified by id.

        Parameters
        ----------
        id : str

        is_pending_sync_reset : typing.Optional[bool]
            Reset pending sync state

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        SessionResponseDto


        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.sessions.update_session(
                id="id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.update_session(
            id, is_pending_sync_reset=is_pending_sync_reset, request_options=request_options
        )
        return _response.data

    async def delete_session(self, id: str, *, request_options: typing.Optional[RequestOptions] = None) -> None:
        """
        Delete a specific session by id.

        Parameters
        ----------
        id : str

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
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.sessions.delete_session(
                id="id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.delete_session(id, request_options=request_options)
        return _response.data

    async def lock_session(self, id: str, *, request_options: typing.Optional[RequestOptions] = None) -> None:
        """
        Lock a specific session by id.

        Parameters
        ----------
        id : str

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
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.sessions.lock_session(
                id="id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.lock_session(id, request_options=request_options)
        return _response.data
