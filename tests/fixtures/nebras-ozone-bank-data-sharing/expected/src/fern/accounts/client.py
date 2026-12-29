

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.account_response import AccountResponse
from ..types.accounts_response import AccountsResponse
from .raw_client import AsyncRawAccountsClient, RawAccountsClient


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

    def find_accounts(
        self, *, account_ids: str, page: int, page_size: int, request_options: typing.Optional[RequestOptions] = None
    ) -> AccountsResponse:
        """
        Return the list of accounts that match the value of the `accountIds` parameter.

        Parameters
        ----------
        account_ids : str
            Comma separated ids of the accounts to be returned.

        page : int
            Page of results to request (standard pagination)

        page_size : int
            Page size to request. Default is 100 to comply with the Operating Guidelines for the Open Finance Framework.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AccountsResponse
            successful operation

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            o3provider_id="YOUR_O3PROVIDER_ID",
            o3aspsp_id="YOUR_O3ASPSP_ID",
            o3caller_org_id="YOUR_O3CALLER_ORG_ID",
            o3caller_client_id="YOUR_O3CALLER_CLIENT_ID",
            o3caller_software_statement_id="YOUR_O3CALLER_SOFTWARE_STATEMENT_ID",
            o3api_uri="YOUR_O3API_URI",
            o3api_operation="YOUR_O3API_OPERATION",
            o3consent_id="YOUR_O3CONSENT_ID",
            o3caller_interaction_id="YOUR_O3CALLER_INTERACTION_ID",
            o3ozone_interaction_id="YOUR_O3OZONE_INTERACTION_ID",
            o3psu_identifier="YOUR_O3PSU_IDENTIFIER",
            api_key="YOUR_API_KEY",
        )
        client.accounts.find_accounts(
            account_ids="accountIds",
            page=1,
            page_size=1,
        )
        """
        _response = self._raw_client.find_accounts(
            account_ids=account_ids, page=page, page_size=page_size, request_options=request_options
        )
        return _response.data

    def find_by_account_id(
        self, account_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AccountResponse:
        """
        Return the account details for the account indicated by the value of the `accountId` parameter.

        Parameters
        ----------
        account_id : str
            Id of the account to be queried

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AccountResponse
            successful operation

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            o3provider_id="YOUR_O3PROVIDER_ID",
            o3aspsp_id="YOUR_O3ASPSP_ID",
            o3caller_org_id="YOUR_O3CALLER_ORG_ID",
            o3caller_client_id="YOUR_O3CALLER_CLIENT_ID",
            o3caller_software_statement_id="YOUR_O3CALLER_SOFTWARE_STATEMENT_ID",
            o3api_uri="YOUR_O3API_URI",
            o3api_operation="YOUR_O3API_OPERATION",
            o3consent_id="YOUR_O3CONSENT_ID",
            o3caller_interaction_id="YOUR_O3CALLER_INTERACTION_ID",
            o3ozone_interaction_id="YOUR_O3OZONE_INTERACTION_ID",
            o3psu_identifier="YOUR_O3PSU_IDENTIFIER",
            api_key="YOUR_API_KEY",
        )
        client.accounts.find_by_account_id(
            account_id="accountId",
        )
        """
        _response = self._raw_client.find_by_account_id(account_id, request_options=request_options)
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

    async def find_accounts(
        self, *, account_ids: str, page: int, page_size: int, request_options: typing.Optional[RequestOptions] = None
    ) -> AccountsResponse:
        """
        Return the list of accounts that match the value of the `accountIds` parameter.

        Parameters
        ----------
        account_ids : str
            Comma separated ids of the accounts to be returned.

        page : int
            Page of results to request (standard pagination)

        page_size : int
            Page size to request. Default is 100 to comply with the Operating Guidelines for the Open Finance Framework.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AccountsResponse
            successful operation

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            o3provider_id="YOUR_O3PROVIDER_ID",
            o3aspsp_id="YOUR_O3ASPSP_ID",
            o3caller_org_id="YOUR_O3CALLER_ORG_ID",
            o3caller_client_id="YOUR_O3CALLER_CLIENT_ID",
            o3caller_software_statement_id="YOUR_O3CALLER_SOFTWARE_STATEMENT_ID",
            o3api_uri="YOUR_O3API_URI",
            o3api_operation="YOUR_O3API_OPERATION",
            o3consent_id="YOUR_O3CONSENT_ID",
            o3caller_interaction_id="YOUR_O3CALLER_INTERACTION_ID",
            o3ozone_interaction_id="YOUR_O3OZONE_INTERACTION_ID",
            o3psu_identifier="YOUR_O3PSU_IDENTIFIER",
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.accounts.find_accounts(
                account_ids="accountIds",
                page=1,
                page_size=1,
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.find_accounts(
            account_ids=account_ids, page=page, page_size=page_size, request_options=request_options
        )
        return _response.data

    async def find_by_account_id(
        self, account_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AccountResponse:
        """
        Return the account details for the account indicated by the value of the `accountId` parameter.

        Parameters
        ----------
        account_id : str
            Id of the account to be queried

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AccountResponse
            successful operation

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            o3provider_id="YOUR_O3PROVIDER_ID",
            o3aspsp_id="YOUR_O3ASPSP_ID",
            o3caller_org_id="YOUR_O3CALLER_ORG_ID",
            o3caller_client_id="YOUR_O3CALLER_CLIENT_ID",
            o3caller_software_statement_id="YOUR_O3CALLER_SOFTWARE_STATEMENT_ID",
            o3api_uri="YOUR_O3API_URI",
            o3api_operation="YOUR_O3API_OPERATION",
            o3consent_id="YOUR_O3CONSENT_ID",
            o3caller_interaction_id="YOUR_O3CALLER_INTERACTION_ID",
            o3ozone_interaction_id="YOUR_O3OZONE_INTERACTION_ID",
            o3psu_identifier="YOUR_O3PSU_IDENTIFIER",
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.accounts.find_by_account_id(
                account_id="accountId",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.find_by_account_id(account_id, request_options=request_options)
        return _response.data
