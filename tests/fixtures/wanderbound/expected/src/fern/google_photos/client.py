

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.match_result import MatchResult
from ..types.picker_session_id import PickerSessionId
from ..types.picker_session_response import PickerSessionResponse
from ..types.session_status_response import SessionStatusResponse
from .raw_client import AsyncRawGooglePhotosClient, RawGooglePhotosClient
from .types.match_media_response_item import MatchMediaResponseItem
from .types.upgrade_media_response_item import UpgradeMediaResponseItem


OMIT = typing.cast(typing.Any, ...)


class GooglePhotosClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawGooglePhotosClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawGooglePhotosClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawGooglePhotosClient
        """
        return self._raw_client

    def authorize(self, *, nonce: str, request_options: typing.Optional[RequestOptions] = None) -> typing.Any:
        """
        Parameters
        ----------
        nonce : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.Any
            Successful Response

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            base_url="https://yourhost.com/path/to/api",
        )
        client.google_photos.authorize(
            nonce="nonce",
        )
        """
        _response = self._raw_client.authorize(nonce=nonce, request_options=request_options)
        return _response.data

    def callback(self, *, code: str, state: str, request_options: typing.Optional[RequestOptions] = None) -> typing.Any:
        """
        Parameters
        ----------
        code : str

        state : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.Any
            Successful Response

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            base_url="https://yourhost.com/path/to/api",
        )
        client.google_photos.callback(
            code="code",
            state="state",
        )
        """
        _response = self._raw_client.callback(code=code, state=state, request_options=request_options)
        return _response.data

    def create_session(
        self, *, max_item_count: typing.Optional[int] = None, request_options: typing.Optional[RequestOptions] = None
    ) -> PickerSessionResponse:
        """
        Parameters
        ----------
        max_item_count : typing.Optional[int]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        PickerSessionResponse
            Successful Response

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            base_url="https://yourhost.com/path/to/api",
        )
        client.google_photos.create_session()
        """
        _response = self._raw_client.create_session(max_item_count=max_item_count, request_options=request_options)
        return _response.data

    def poll_session(
        self, session_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> SessionStatusResponse:
        """
        Parameters
        ----------
        session_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        SessionStatusResponse
            Successful Response

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            base_url="https://yourhost.com/path/to/api",
        )
        client.google_photos.poll_session(
            session_id="session_id",
        )
        """
        _response = self._raw_client.poll_session(session_id, request_options=request_options)
        return _response.data

    def close_session(self, session_id: str, *, request_options: typing.Optional[RequestOptions] = None) -> None:
        """
        Parameters
        ----------
        session_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            base_url="https://yourhost.com/path/to/api",
        )
        client.google_photos.close_session(
            session_id="session_id",
        )
        """
        _response = self._raw_client.close_session(session_id, request_options=request_options)
        return _response.data

    def match_media(
        self, aid: str, *, session_id: PickerSessionId, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.Iterator[typing.List[MatchMediaResponseItem]]:
        """
        Parameters
        ----------
        aid : str

        session_id : PickerSessionId

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Yields
        ------
        typing.Iterator[typing.List[MatchMediaResponseItem]]
            Successful Response

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            base_url="https://yourhost.com/path/to/api",
        )
        response = client.google_photos.match_media(
            aid="aid",
            session_id="session_id",
        )
        for chunk in response:
            yield chunk
        """
        with self._raw_client.match_media(aid, session_id=session_id, request_options=request_options) as r:
            yield from r.data

    def upgrade_media(
        self,
        aid: str,
        *,
        session_ids: typing.Sequence[PickerSessionId],
        matches: typing.Sequence[MatchResult],
        request_options: typing.Optional[RequestOptions] = None,
    ) -> typing.Iterator[typing.List[UpgradeMediaResponseItem]]:
        """
        Parameters
        ----------
        aid : str

        session_ids : typing.Sequence[PickerSessionId]

        matches : typing.Sequence[MatchResult]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Yields
        ------
        typing.Iterator[typing.List[UpgradeMediaResponseItem]]
            Successful Response

        Examples
        --------
        from fern import FernApi, MatchResult

        client = FernApi(
            base_url="https://yourhost.com/path/to/api",
        )
        response = client.google_photos.upgrade_media(
            aid="aid",
            session_ids=["session_ids"],
            matches=[
                MatchResult(
                    local_name="local_name",
                    google_id="google_id",
                    distance=1,
                )
            ],
        )
        for chunk in response:
            yield chunk
        """
        with self._raw_client.upgrade_media(
            aid, session_ids=session_ids, matches=matches, request_options=request_options
        ) as r:
            yield from r.data

    def disconnect(self, *, request_options: typing.Optional[RequestOptions] = None) -> None:
        """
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
            base_url="https://yourhost.com/path/to/api",
        )
        client.google_photos.disconnect()
        """
        _response = self._raw_client.disconnect(request_options=request_options)
        return _response.data


class AsyncGooglePhotosClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawGooglePhotosClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawGooglePhotosClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawGooglePhotosClient
        """
        return self._raw_client

    async def authorize(self, *, nonce: str, request_options: typing.Optional[RequestOptions] = None) -> typing.Any:
        """
        Parameters
        ----------
        nonce : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.Any
            Successful Response

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.google_photos.authorize(
                nonce="nonce",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.authorize(nonce=nonce, request_options=request_options)
        return _response.data

    async def callback(
        self, *, code: str, state: str, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.Any:
        """
        Parameters
        ----------
        code : str

        state : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.Any
            Successful Response

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.google_photos.callback(
                code="code",
                state="state",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.callback(code=code, state=state, request_options=request_options)
        return _response.data

    async def create_session(
        self, *, max_item_count: typing.Optional[int] = None, request_options: typing.Optional[RequestOptions] = None
    ) -> PickerSessionResponse:
        """
        Parameters
        ----------
        max_item_count : typing.Optional[int]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        PickerSessionResponse
            Successful Response

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.google_photos.create_session()


        asyncio.run(main())
        """
        _response = await self._raw_client.create_session(
            max_item_count=max_item_count, request_options=request_options
        )
        return _response.data

    async def poll_session(
        self, session_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> SessionStatusResponse:
        """
        Parameters
        ----------
        session_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        SessionStatusResponse
            Successful Response

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.google_photos.poll_session(
                session_id="session_id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.poll_session(session_id, request_options=request_options)
        return _response.data

    async def close_session(self, session_id: str, *, request_options: typing.Optional[RequestOptions] = None) -> None:
        """
        Parameters
        ----------
        session_id : str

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
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.google_photos.close_session(
                session_id="session_id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.close_session(session_id, request_options=request_options)
        return _response.data

    async def match_media(
        self, aid: str, *, session_id: PickerSessionId, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.AsyncIterator[typing.List[MatchMediaResponseItem]]:
        """
        Parameters
        ----------
        aid : str

        session_id : PickerSessionId

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Yields
        ------
        typing.AsyncIterator[typing.List[MatchMediaResponseItem]]
            Successful Response

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            response = client.google_photos.match_media(
                aid="aid",
                session_id="session_id",
            )
            async for chunk in response:
                yield chunk


        asyncio.run(main())
        """
        async with self._raw_client.match_media(aid, session_id=session_id, request_options=request_options) as r:
            async for _chunk in r.data:
                yield _chunk

    async def upgrade_media(
        self,
        aid: str,
        *,
        session_ids: typing.Sequence[PickerSessionId],
        matches: typing.Sequence[MatchResult],
        request_options: typing.Optional[RequestOptions] = None,
    ) -> typing.AsyncIterator[typing.List[UpgradeMediaResponseItem]]:
        """
        Parameters
        ----------
        aid : str

        session_ids : typing.Sequence[PickerSessionId]

        matches : typing.Sequence[MatchResult]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Yields
        ------
        typing.AsyncIterator[typing.List[UpgradeMediaResponseItem]]
            Successful Response

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi, MatchResult

        client = AsyncFernApi(
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            response = client.google_photos.upgrade_media(
                aid="aid",
                session_ids=["session_ids"],
                matches=[
                    MatchResult(
                        local_name="local_name",
                        google_id="google_id",
                        distance=1,
                    )
                ],
            )
            async for chunk in response:
                yield chunk


        asyncio.run(main())
        """
        async with self._raw_client.upgrade_media(
            aid, session_ids=session_ids, matches=matches, request_options=request_options
        ) as r:
            async for _chunk in r.data:
                yield _chunk

    async def disconnect(self, *, request_options: typing.Optional[RequestOptions] = None) -> None:
        """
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
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.google_photos.disconnect()


        asyncio.run(main())
        """
        _response = await self._raw_client.disconnect(request_options=request_options)
        return _response.data
