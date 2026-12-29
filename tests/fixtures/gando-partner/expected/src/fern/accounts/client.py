

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from .raw_client import AsyncRawAccountsClient, RawAccountsClient
from .types.accounts_list_request_status import AccountsListRequestStatus
from .types.accounts_list_response import AccountsListResponse
from .types.accounts_revoke_response import AccountsRevokeResponse


class AccountsClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawAccountsClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawAccountsClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawAccountsClient
        """
        return self._raw_client

    def list(
        self,
        *,
        status: typing.Optional[AccountsListRequestStatus] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AccountsListResponse:
        """
        Returns rental operator accounts linked to your partner. Filter with `status`: `active` (default), `revoked`, or `all`.

        Parameters
        ----------
        status : typing.Optional[AccountsListRequestStatus]
            Filter linked accounts: `active` (default, operable links), `revoked` (disconnected), or `all`.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AccountsListResponse
            Linked accounts

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
        )
        client.accounts.list()
        """
        _response = self._raw_client.list(status=status, request_options=request_options)
        return _response.data

    def revoke(self, id: str, *, request_options: typing.Optional[RequestOptions] = None) -> AccountsRevokeResponse:
        """
        Revokes the link between your partner and the given rental operator `account_id`. Further deposit operations for that account return **403** until re-linked.

        Parameters
        ----------
        id : str
            Rental operator account id (`accountId`)

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AccountsRevokeResponse
            Link revoked

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
        )
        client.accounts.revoke(
            id="id",
        )
        """
        _response = self._raw_client.revoke(id, request_options=request_options)
        return _response.data


class AsyncAccountsClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawAccountsClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawAccountsClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawAccountsClient
        """
        return self._raw_client

    async def list(
        self,
        *,
        status: typing.Optional[AccountsListRequestStatus] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AccountsListResponse:
        """
        Returns rental operator accounts linked to your partner. Filter with `status`: `active` (default), `revoked`, or `all`.

        Parameters
        ----------
        status : typing.Optional[AccountsListRequestStatus]
            Filter linked accounts: `active` (default, operable links), `revoked` (disconnected), or `all`.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AccountsListResponse
            Linked accounts

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.accounts.list()


        asyncio.run(main())
        """
        _response = await self._raw_client.list(status=status, request_options=request_options)
        return _response.data

    async def revoke(
        self, id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AccountsRevokeResponse:
        """
        Revokes the link between your partner and the given rental operator `account_id`. Further deposit operations for that account return **403** until re-linked.

        Parameters
        ----------
        id : str
            Rental operator account id (`accountId`)

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AccountsRevokeResponse
            Link revoked

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.accounts.revoke(
                id="id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.revoke(id, request_options=request_options)
        return _response.data
