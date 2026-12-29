

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.transaction_filter_date_time import TransactionFilterDateTime
from ..types.transactions_response import TransactionsResponse
from .raw_client import AsyncRawTransactionsClient, RawTransactionsClient


class TransactionsClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawTransactionsClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawTransactionsClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawTransactionsClient
        """
        return self._raw_client

    def find_transactions_by_account_id(
        self,
        account_id: str,
        *,
        page: int,
        page_size: int,
        from_booking_date_time: typing.Optional[TransactionFilterDateTime] = None,
        to_booking_date_time: typing.Optional[TransactionFilterDateTime] = None,
        o3fx_transactions: typing.Optional[bool] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> TransactionsResponse:
        """
        Return all transactions for the account, filtered on date range parameters as required.

        Parameters
        ----------
        account_id : str
            Id of the account to be queried

        page : int
            Page of results to request (standard pagination)

        page_size : int
            Page size to request. Default is 100 to comply with the Operating Guidelines for the Open Finance Framework.

        from_booking_date_time : typing.Optional[TransactionFilterDateTime]
            If specified, the API should only return transactions which have a `bookingDateTime` that occurs on or after the specified date-time.

        to_booking_date_time : typing.Optional[TransactionFilterDateTime]
            If specified, the API should only return transactions which have a `bookingDateTime` that occurs on or before the specified date-time.

        o3fx_transactions : typing.Optional[bool]
            Indicates that only FX-related transactions should be returned, based on permissions set in the related consent

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        TransactionsResponse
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
        client.transactions.find_transactions_by_account_id(
            account_id="abc-123",
            page=1,
            page_size=1,
        )
        """
        _response = self._raw_client.find_transactions_by_account_id(
            account_id,
            page=page,
            page_size=page_size,
            from_booking_date_time=from_booking_date_time,
            to_booking_date_time=to_booking_date_time,
            o3fx_transactions=o3fx_transactions,
            request_options=request_options,
        )
        return _response.data


class AsyncTransactionsClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawTransactionsClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawTransactionsClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawTransactionsClient
        """
        return self._raw_client

    async def find_transactions_by_account_id(
        self,
        account_id: str,
        *,
        page: int,
        page_size: int,
        from_booking_date_time: typing.Optional[TransactionFilterDateTime] = None,
        to_booking_date_time: typing.Optional[TransactionFilterDateTime] = None,
        o3fx_transactions: typing.Optional[bool] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> TransactionsResponse:
        """
        Return all transactions for the account, filtered on date range parameters as required.

        Parameters
        ----------
        account_id : str
            Id of the account to be queried

        page : int
            Page of results to request (standard pagination)

        page_size : int
            Page size to request. Default is 100 to comply with the Operating Guidelines for the Open Finance Framework.

        from_booking_date_time : typing.Optional[TransactionFilterDateTime]
            If specified, the API should only return transactions which have a `bookingDateTime` that occurs on or after the specified date-time.

        to_booking_date_time : typing.Optional[TransactionFilterDateTime]
            If specified, the API should only return transactions which have a `bookingDateTime` that occurs on or before the specified date-time.

        o3fx_transactions : typing.Optional[bool]
            Indicates that only FX-related transactions should be returned, based on permissions set in the related consent

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        TransactionsResponse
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
            await client.transactions.find_transactions_by_account_id(
                account_id="abc-123",
                page=1,
                page_size=1,
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.find_transactions_by_account_id(
            account_id,
            page=page,
            page_size=page_size,
            from_booking_date_time=from_booking_date_time,
            to_booking_date_time=to_booking_date_time,
            o3fx_transactions=o3fx_transactions,
            request_options=request_options,
        )
        return _response.data
