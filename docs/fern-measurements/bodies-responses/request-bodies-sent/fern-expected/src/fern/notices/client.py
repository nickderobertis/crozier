

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.lamp import Lamp
from ..types.receipt import Receipt
from .raw_client import AsyncRawNoticesClient, RawNoticesClient


OMIT = typing.cast(typing.Any, ...)


class NoticesClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawNoticesClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawNoticesClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawNoticesClient
        """
        return self._raw_client

    def send_notices(
        self,
        *,
        request: typing.Optional[typing.Dict[str, typing.Optional[str]]] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> Receipt:
        """
        Parameters
        ----------
        request : typing.Optional[typing.Dict[str, typing.Optional[str]]]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Receipt
            Done.

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            base_url="https://yourhost.com/path/to/api",
        )
        client.notices.send_notices(
            request={},
        )
        """
        _response = self._raw_client.send_notices(request=request, request_options=request_options)
        return _response.data

    def send_lamp_notices(
        self,
        *,
        request: typing.Optional[typing.Dict[str, typing.Optional[Lamp]]] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> Receipt:
        """
        Parameters
        ----------
        request : typing.Optional[typing.Dict[str, typing.Optional[Lamp]]]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Receipt
            Done.

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            base_url="https://yourhost.com/path/to/api",
        )
        client.notices.send_lamp_notices(
            request={},
        )
        """
        _response = self._raw_client.send_lamp_notices(request=request, request_options=request_options)
        return _response.data


class AsyncNoticesClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawNoticesClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawNoticesClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawNoticesClient
        """
        return self._raw_client

    async def send_notices(
        self,
        *,
        request: typing.Optional[typing.Dict[str, typing.Optional[str]]] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> Receipt:
        """
        Parameters
        ----------
        request : typing.Optional[typing.Dict[str, typing.Optional[str]]]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Receipt
            Done.

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.notices.send_notices(
                request={},
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.send_notices(request=request, request_options=request_options)
        return _response.data

    async def send_lamp_notices(
        self,
        *,
        request: typing.Optional[typing.Dict[str, typing.Optional[Lamp]]] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> Receipt:
        """
        Parameters
        ----------
        request : typing.Optional[typing.Dict[str, typing.Optional[Lamp]]]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Receipt
            Done.

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.notices.send_lamp_notices(
                request={},
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.send_lamp_notices(request=request, request_options=request_options)
        return _response.data
