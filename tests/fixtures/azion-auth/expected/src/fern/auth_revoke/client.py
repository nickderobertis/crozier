

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.state_executed_response import StateExecutedResponse
from .raw_client import AsyncRawAuthRevokeClient, RawAuthRevokeClient


OMIT = typing.cast(typing.Any, ...)


class AuthRevokeClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawAuthRevokeClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawAuthRevokeClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawAuthRevokeClient
        """
        return self._raw_client

    def auth_user_revoke(
        self, *, request: typing.Any, request_options: typing.Optional[RequestOptions] = None
    ) -> StateExecutedResponse:
        """
        Revoke refresh token via a POST request.

        Parameters
        ----------
        request : typing.Any

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        StateExecutedResponse
            Revoke successfully executed.

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            authorization="YOUR_AUTHORIZATION",
            token="YOUR_TOKEN",
        )
        client.auth_revoke.auth_user_revoke(
            request={"key": "value"},
        )
        """
        _response = self._raw_client.auth_user_revoke(request=request, request_options=request_options)
        return _response.data


class AsyncAuthRevokeClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawAuthRevokeClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawAuthRevokeClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawAuthRevokeClient
        """
        return self._raw_client

    async def auth_user_revoke(
        self, *, request: typing.Any, request_options: typing.Optional[RequestOptions] = None
    ) -> StateExecutedResponse:
        """
        Revoke refresh token via a POST request.

        Parameters
        ----------
        request : typing.Any

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        StateExecutedResponse
            Revoke successfully executed.

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            authorization="YOUR_AUTHORIZATION",
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.auth_revoke.auth_user_revoke(
                request={"key": "value"},
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.auth_user_revoke(request=request, request_options=request_options)
        return _response.data
