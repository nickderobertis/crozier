

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from .raw_client import AsyncRawMessageServiceV1Client, RawMessageServiceV1Client


OMIT = typing.cast(typing.Any, ...)


class MessageServiceV1Client:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawMessageServiceV1Client(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawMessageServiceV1Client:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawMessageServiceV1Client
        """
        return self._raw_client

    def send_message(
        self, *, recipient_uri: str, message: str, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.Any:
        """
        <b>Roles Required:</b> api-access<br>

        Parameters
        ----------
        recipient_uri : str

        message : str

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
        client.message_service_v1.send_message(
            recipient_uri="recipientUri",
            message="message",
        )
        """
        _response = self._raw_client.send_message(
            recipient_uri=recipient_uri, message=message, request_options=request_options
        )
        return _response.data

    def get_supported_uri_schemes(self, *, request_options: typing.Optional[RequestOptions] = None) -> typing.Any:
        """
        <b>Roles Required:</b> api-access<br>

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
        client.message_service_v1.get_supported_uri_schemes()
        """
        _response = self._raw_client.get_supported_uri_schemes(request_options=request_options)
        return _response.data


class AsyncMessageServiceV1Client:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawMessageServiceV1Client(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawMessageServiceV1Client:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawMessageServiceV1Client
        """
        return self._raw_client

    async def send_message(
        self, *, recipient_uri: str, message: str, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.Any:
        """
        <b>Roles Required:</b> api-access<br>

        Parameters
        ----------
        recipient_uri : str

        message : str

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
            await client.message_service_v1.send_message(
                recipient_uri="recipientUri",
                message="message",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.send_message(
            recipient_uri=recipient_uri, message=message, request_options=request_options
        )
        return _response.data

    async def get_supported_uri_schemes(self, *, request_options: typing.Optional[RequestOptions] = None) -> typing.Any:
        """
        <b>Roles Required:</b> api-access<br>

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
            await client.message_service_v1.get_supported_uri_schemes()


        asyncio.run(main())
        """
        _response = await self._raw_client.get_supported_uri_schemes(request_options=request_options)
        return _response.data
