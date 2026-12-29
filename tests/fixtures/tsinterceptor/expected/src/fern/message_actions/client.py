

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from .raw_client import AsyncRawMessageActionsClient, RawMessageActionsClient


class MessageActionsClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawMessageActionsClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawMessageActionsClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawMessageActionsClient
        """
        return self._raw_client

    def get_recommended_actions_for_a_message(
        self, message_id: int, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.Dict[str, typing.Any]:
        """
        Parameters
        ----------
        message_id : int

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.Dict[str, typing.Any]
            JSON-API style payloads; messageAction may be null

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.message_actions.get_recommended_actions_for_a_message(
            message_id=1,
        )
        """
        _response = self._raw_client.get_recommended_actions_for_a_message(message_id, request_options=request_options)
        return _response.data


class AsyncMessageActionsClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawMessageActionsClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawMessageActionsClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawMessageActionsClient
        """
        return self._raw_client

    async def get_recommended_actions_for_a_message(
        self, message_id: int, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.Dict[str, typing.Any]:
        """
        Parameters
        ----------
        message_id : int

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.Dict[str, typing.Any]
            JSON-API style payloads; messageAction may be null

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.message_actions.get_recommended_actions_for_a_message(
                message_id=1,
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_recommended_actions_for_a_message(
            message_id, request_options=request_options
        )
        return _response.data
