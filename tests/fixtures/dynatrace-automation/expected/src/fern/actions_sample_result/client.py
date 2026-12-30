

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from .raw_client import AsyncRawActionsSampleResultClient, RawActionsSampleResultClient


class ActionsSampleResultClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawActionsSampleResultClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawActionsSampleResultClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawActionsSampleResultClient
        """
        return self._raw_client

    def get_action_sample_result(
        self, action_identifier: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.Any:
        """
        **Required scope:** automation:workflows:read

        Parameters
        ----------
        action_identifier : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.Any


        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.actions_sample_result.get_action_sample_result(
            action_identifier="actionIdentifier",
        )
        """
        _response = self._raw_client.get_action_sample_result(action_identifier, request_options=request_options)
        return _response.data


class AsyncActionsSampleResultClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawActionsSampleResultClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawActionsSampleResultClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawActionsSampleResultClient
        """
        return self._raw_client

    async def get_action_sample_result(
        self, action_identifier: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.Any:
        """
        **Required scope:** automation:workflows:read

        Parameters
        ----------
        action_identifier : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.Any


        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.actions_sample_result.get_action_sample_result(
                action_identifier="actionIdentifier",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_action_sample_result(action_identifier, request_options=request_options)
        return _response.data
