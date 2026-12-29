

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from .raw_client import AsyncRawAuthenticationAdminClient, RawAuthenticationAdminClient


class AuthenticationAdminClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawAuthenticationAdminClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawAuthenticationAdminClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawAuthenticationAdminClient
        """
        return self._raw_client

    def unlink_all_o_auth_accounts_admin(self, *, request_options: typing.Optional[RequestOptions] = None) -> None:
        """
        Unlinks all OAuth accounts associated with user accounts in the system.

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
        client.authentication_admin.unlink_all_o_auth_accounts_admin()
        """
        _response = self._raw_client.unlink_all_o_auth_accounts_admin(request_options=request_options)
        return _response.data


class AsyncAuthenticationAdminClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawAuthenticationAdminClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawAuthenticationAdminClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawAuthenticationAdminClient
        """
        return self._raw_client

    async def unlink_all_o_auth_accounts_admin(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> None:
        """
        Unlinks all OAuth accounts associated with user accounts in the system.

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
            await client.authentication_admin.unlink_all_o_auth_accounts_admin()


        asyncio.run(main())
        """
        _response = await self._raw_client.unlink_all_o_auth_accounts_admin(request_options=request_options)
        return _response.data
