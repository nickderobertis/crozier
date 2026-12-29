

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.lock_info1 import LockInfo1
from ..types.lock_response import LockResponse
from .raw_client import AsyncRawLegacyClient, RawLegacyClient


class LegacyClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawLegacyClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawLegacyClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawLegacyClient
        """
        return self._raw_client

    def post_event(self, *, request_options: typing.Optional[RequestOptions] = None) -> typing.Any:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.Any
            OK

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.legacy.post_event()
        """
        _response = self._raw_client.post_event(request_options=request_options)
        return _response.data

    def acquire_or_release_locks(self, *, request_options: typing.Optional[RequestOptions] = None) -> LockResponse:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        LockResponse
            OK

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.legacy.acquire_or_release_locks()
        """
        _response = self._raw_client.acquire_or_release_locks(request_options=request_options)
        return _response.data

    def is_locked(self, *, request_options: typing.Optional[RequestOptions] = None) -> str:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        str
            OK

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.legacy.is_locked()
        """
        _response = self._raw_client.is_locked(request_options=request_options)
        return _response.data

    def get_lock_info(
        self, *, object_id: typing.Optional[str] = None, request_options: typing.Optional[RequestOptions] = None
    ) -> LockInfo1:
        """
        Parameters
        ----------
        object_id : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        LockInfo1
            OK

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.legacy.get_lock_info()
        """
        _response = self._raw_client.get_lock_info(object_id=object_id, request_options=request_options)
        return _response.data


class AsyncLegacyClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawLegacyClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawLegacyClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawLegacyClient
        """
        return self._raw_client

    async def post_event(self, *, request_options: typing.Optional[RequestOptions] = None) -> typing.Any:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.Any
            OK

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.legacy.post_event()


        asyncio.run(main())
        """
        _response = await self._raw_client.post_event(request_options=request_options)
        return _response.data

    async def acquire_or_release_locks(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> LockResponse:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        LockResponse
            OK

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.legacy.acquire_or_release_locks()


        asyncio.run(main())
        """
        _response = await self._raw_client.acquire_or_release_locks(request_options=request_options)
        return _response.data

    async def is_locked(self, *, request_options: typing.Optional[RequestOptions] = None) -> str:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        str
            OK

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.legacy.is_locked()


        asyncio.run(main())
        """
        _response = await self._raw_client.is_locked(request_options=request_options)
        return _response.data

    async def get_lock_info(
        self, *, object_id: typing.Optional[str] = None, request_options: typing.Optional[RequestOptions] = None
    ) -> LockInfo1:
        """
        Parameters
        ----------
        object_id : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        LockInfo1
            OK

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.legacy.get_lock_info()


        asyncio.run(main())
        """
        _response = await self._raw_client.get_lock_info(object_id=object_id, request_options=request_options)
        return _response.data
