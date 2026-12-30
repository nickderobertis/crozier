

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.get_q_messages_response import GetQMessagesResponse
from ..types.post_q_messages_response import PostQMessagesResponse
from .raw_client import AsyncRawQClient, RawQClient
from .types.create_request_messages import CreateRequestMessages


class QClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawQClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawQClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawQClient
        """
        return self._raw_client

    def list(
        self,
        *,
        page: typing.Optional[int] = None,
        page_size: typing.Optional[int] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> GetQMessagesResponse:
        """
        Get a list of messages that have been sent to Deplio Q and their responses (if any).

        Parameters
        ----------
        page : typing.Optional[int]

        page_size : typing.Optional[int]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        GetQMessagesResponse
            List of messages and their responses

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.q.list()
        """
        _response = self._raw_client.list(page=page, page_size=page_size, request_options=request_options)
        return _response.data

    def create(
        self, *, messages: CreateRequestMessages, request_options: typing.Optional[RequestOptions] = None
    ) -> PostQMessagesResponse:
        """
        Send messages to Deplio Q to be processed asynchronously.

        Parameters
        ----------
        messages : CreateRequestMessages

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        PostQMessagesResponse
            List of request IDs and number of messages delivered

        Examples
        --------
        from fern import FernApi, HttpMethod, QMessage

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.q.create(
            messages=QMessage(
                destination="x",
                method=HttpMethod.GET,
            ),
        )
        """
        _response = self._raw_client.create(messages=messages, request_options=request_options)
        return _response.data


class AsyncQClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawQClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawQClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawQClient
        """
        return self._raw_client

    async def list(
        self,
        *,
        page: typing.Optional[int] = None,
        page_size: typing.Optional[int] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> GetQMessagesResponse:
        """
        Get a list of messages that have been sent to Deplio Q and their responses (if any).

        Parameters
        ----------
        page : typing.Optional[int]

        page_size : typing.Optional[int]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        GetQMessagesResponse
            List of messages and their responses

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.q.list()


        asyncio.run(main())
        """
        _response = await self._raw_client.list(page=page, page_size=page_size, request_options=request_options)
        return _response.data

    async def create(
        self, *, messages: CreateRequestMessages, request_options: typing.Optional[RequestOptions] = None
    ) -> PostQMessagesResponse:
        """
        Send messages to Deplio Q to be processed asynchronously.

        Parameters
        ----------
        messages : CreateRequestMessages

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        PostQMessagesResponse
            List of request IDs and number of messages delivered

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi, HttpMethod, QMessage

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.q.create(
                messages=QMessage(
                    destination="x",
                    method=HttpMethod.GET,
                ),
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.create(messages=messages, request_options=request_options)
        return _response.data
