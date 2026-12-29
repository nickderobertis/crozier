

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.lock_info import LockInfo
from .raw_client import AsyncRawLocksServiceV1Client, RawLocksServiceV1Client


class LocksServiceV1Client:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawLocksServiceV1Client(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawLocksServiceV1Client:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawLocksServiceV1Client
        """
        return self._raw_client

    def get_locks(self, *, request_options: typing.Optional[RequestOptions] = None) -> typing.List[LockInfo]:
        """
        <b>Roles Required:</b> api-access,ict-administrator<br>

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[LockInfo]
            OK

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.locks_service_v1.get_locks()
        """
        _response = self._raw_client.get_locks(request_options=request_options)
        return _response.data


class AsyncLocksServiceV1Client:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawLocksServiceV1Client(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawLocksServiceV1Client:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawLocksServiceV1Client
        """
        return self._raw_client

    async def get_locks(self, *, request_options: typing.Optional[RequestOptions] = None) -> typing.List[LockInfo]:
        """
        <b>Roles Required:</b> api-access,ict-administrator<br>

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[LockInfo]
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
            await client.locks_service_v1.get_locks()


        asyncio.run(main())
        """
        _response = await self._raw_client.get_locks(request_options=request_options)
        return _response.data
