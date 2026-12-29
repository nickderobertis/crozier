

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.standing_orders_response import StandingOrdersResponse
from .raw_client import AsyncRawStandingOrdersClient, RawStandingOrdersClient


class StandingOrdersClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawStandingOrdersClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawStandingOrdersClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawStandingOrdersClient
        """
        return self._raw_client

    def find_standing_order_by_account_id(
        self, account_id: str, *, page: int, page_size: int, request_options: typing.Optional[RequestOptions] = None
    ) -> StandingOrdersResponse:
        """
        Return the standing orders for the account specified by the accountId

        Parameters
        ----------
        account_id : str
            Id of the account to be queried

        page : int
            Page of results to request (standard pagination)

        page_size : int
            Page size to request. Default is 100 to comply with the Operating Guidelines for the Open Finance Framework.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        StandingOrdersResponse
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
        client.standing_orders.find_standing_order_by_account_id(
            account_id="accountId",
            page=1,
            page_size=1,
        )
        """
        _response = self._raw_client.find_standing_order_by_account_id(
            account_id, page=page, page_size=page_size, request_options=request_options
        )
        return _response.data


class AsyncStandingOrdersClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawStandingOrdersClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawStandingOrdersClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawStandingOrdersClient
        """
        return self._raw_client

    async def find_standing_order_by_account_id(
        self, account_id: str, *, page: int, page_size: int, request_options: typing.Optional[RequestOptions] = None
    ) -> StandingOrdersResponse:
        """
        Return the standing orders for the account specified by the accountId

        Parameters
        ----------
        account_id : str
            Id of the account to be queried

        page : int
            Page of results to request (standard pagination)

        page_size : int
            Page size to request. Default is 100 to comply with the Operating Guidelines for the Open Finance Framework.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        StandingOrdersResponse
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
            await client.standing_orders.find_standing_order_by_account_id(
                account_id="accountId",
                page=1,
                page_size=1,
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.find_standing_order_by_account_id(
            account_id, page=page, page_size=page_size, request_options=request_options
        )
        return _response.data
