

import datetime as dt
import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from .raw_client import AsyncRawStatementsClient, RawStatementsClient
from .types.get_statements_by_account_id_response import GetStatementsByAccountIdResponse


class StatementsClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawStatementsClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawStatementsClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawStatementsClient
        """
        return self._raw_client

    def get_statements_by_account_id(
        self,
        account_id: str,
        *,
        page: int,
        page_size: int,
        from_statement_date: typing.Optional[dt.date] = None,
        to_statement_date: typing.Optional[dt.date] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> GetStatementsByAccountIdResponse:
        """
        Parameters
        ----------
        account_id : str
            Id of the account to be queried

        page : int
            Page of results to request (standard pagination)

        page_size : int
            Page size to request. Default is 100 to comply with the Operating Guidelines for the Open Finance Framework.

        from_statement_date : typing.Optional[dt.date]
            Start date for filtering of the Statements on the OpeningDate field. If this is not populated, the start date will be open ended

        to_statement_date : typing.Optional[dt.date]
            End date for filtering of the Statements on the OpeningDate.  If this is not populated, the end date will be open ended

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        GetStatementsByAccountIdResponse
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
        client.statements.get_statements_by_account_id(
            account_id="accountId",
            page=1,
            page_size=1,
        )
        """
        _response = self._raw_client.get_statements_by_account_id(
            account_id,
            page=page,
            page_size=page_size,
            from_statement_date=from_statement_date,
            to_statement_date=to_statement_date,
            request_options=request_options,
        )
        return _response.data


class AsyncStatementsClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawStatementsClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawStatementsClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawStatementsClient
        """
        return self._raw_client

    async def get_statements_by_account_id(
        self,
        account_id: str,
        *,
        page: int,
        page_size: int,
        from_statement_date: typing.Optional[dt.date] = None,
        to_statement_date: typing.Optional[dt.date] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> GetStatementsByAccountIdResponse:
        """
        Parameters
        ----------
        account_id : str
            Id of the account to be queried

        page : int
            Page of results to request (standard pagination)

        page_size : int
            Page size to request. Default is 100 to comply with the Operating Guidelines for the Open Finance Framework.

        from_statement_date : typing.Optional[dt.date]
            Start date for filtering of the Statements on the OpeningDate field. If this is not populated, the start date will be open ended

        to_statement_date : typing.Optional[dt.date]
            End date for filtering of the Statements on the OpeningDate.  If this is not populated, the end date will be open ended

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        GetStatementsByAccountIdResponse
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
            await client.statements.get_statements_by_account_id(
                account_id="accountId",
                page=1,
                page_size=1,
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_statements_by_account_id(
            account_id,
            page=page,
            page_size=page_size,
            from_statement_date=from_statement_date,
            to_statement_date=to_statement_date,
            request_options=request_options,
        )
        return _response.data
