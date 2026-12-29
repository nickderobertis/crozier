

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.confirmation_response import ConfirmationResponse
from ..types.customer_response import CustomerResponse
from ..types.customers_response import CustomersResponse
from .raw_client import AsyncRawCustomersClient, RawCustomersClient
from .types.confirmation_request_data import ConfirmationRequestData


OMIT = typing.cast(typing.Any, ...)


class CustomersClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawCustomersClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawCustomersClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawCustomersClient
        """
        return self._raw_client

    def find_customer(self, *, request_options: typing.Optional[RequestOptions] = None) -> CustomerResponse:
        """
        Return the customer details for the User identified by the `o3-psu-identifier` header.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        CustomerResponse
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
        client.customers.find_customer()
        """
        _response = self._raw_client.find_customer(request_options=request_options)
        return _response.data

    def find_customer_for_cop(
        self,
        *,
        page: int,
        page_size: int,
        data: typing.Optional[ConfirmationRequestData] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> ConfirmationResponse:
        """
        The API is used by Ozone to find customer records from the LFI based on a confirmation of payee query.

        Ozone will send a query to the LFI that identifies a customer account. The financial institution must return the customer records associated with specified account.

        Ozone takes on the responsibility of implementing the COP name matching rules. The financial institution must return the customer records that match the COP query.

        The financial institution may return multiple customer records for a single account. (e.g. for joint accounts)

        In situations where the customer is not found, the financial institution must return a success status code `200` with an empty `data` object. e.g.
          - account is not found
          - account is under a bar
          - customer has opted out of COP

        Note that this operation is not carried out under a consent and the call will not have a `o3-consent-id` header

        Parameters
        ----------
        page : int
            Page of results to request (standard pagination)

        page_size : int
            Page size to request. Default is 100 to comply with the Operating Guidelines for the Open Finance Framework.

        data : typing.Optional[ConfirmationRequestData]
            Primary data for the resource.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ConfirmationResponse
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
        client.customers.find_customer_for_cop(
            page=1,
            page_size=1,
        )
        """
        _response = self._raw_client.find_customer_for_cop(
            page=page, page_size=page_size, data=data, request_options=request_options
        )
        return _response.data

    def find_customer_by_account_id(
        self, account_id: str, *, page: int, page_size: int, request_options: typing.Optional[RequestOptions] = None
    ) -> CustomersResponse:
        """
        Return the customer details for the account specified by the accountId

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
        CustomersResponse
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
        client.customers.find_customer_by_account_id(
            account_id="abc-123",
            page=1,
            page_size=1,
        )
        """
        _response = self._raw_client.find_customer_by_account_id(
            account_id, page=page, page_size=page_size, request_options=request_options
        )
        return _response.data


class AsyncCustomersClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawCustomersClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawCustomersClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawCustomersClient
        """
        return self._raw_client

    async def find_customer(self, *, request_options: typing.Optional[RequestOptions] = None) -> CustomerResponse:
        """
        Return the customer details for the User identified by the `o3-psu-identifier` header.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        CustomerResponse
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
            await client.customers.find_customer()


        asyncio.run(main())
        """
        _response = await self._raw_client.find_customer(request_options=request_options)
        return _response.data

    async def find_customer_for_cop(
        self,
        *,
        page: int,
        page_size: int,
        data: typing.Optional[ConfirmationRequestData] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> ConfirmationResponse:
        """
        The API is used by Ozone to find customer records from the LFI based on a confirmation of payee query.

        Ozone will send a query to the LFI that identifies a customer account. The financial institution must return the customer records associated with specified account.

        Ozone takes on the responsibility of implementing the COP name matching rules. The financial institution must return the customer records that match the COP query.

        The financial institution may return multiple customer records for a single account. (e.g. for joint accounts)

        In situations where the customer is not found, the financial institution must return a success status code `200` with an empty `data` object. e.g.
          - account is not found
          - account is under a bar
          - customer has opted out of COP

        Note that this operation is not carried out under a consent and the call will not have a `o3-consent-id` header

        Parameters
        ----------
        page : int
            Page of results to request (standard pagination)

        page_size : int
            Page size to request. Default is 100 to comply with the Operating Guidelines for the Open Finance Framework.

        data : typing.Optional[ConfirmationRequestData]
            Primary data for the resource.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ConfirmationResponse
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
            await client.customers.find_customer_for_cop(
                page=1,
                page_size=1,
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.find_customer_for_cop(
            page=page, page_size=page_size, data=data, request_options=request_options
        )
        return _response.data

    async def find_customer_by_account_id(
        self, account_id: str, *, page: int, page_size: int, request_options: typing.Optional[RequestOptions] = None
    ) -> CustomersResponse:
        """
        Return the customer details for the account specified by the accountId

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
        CustomersResponse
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
            await client.customers.find_customer_by_account_id(
                account_id="abc-123",
                page=1,
                page_size=1,
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.find_customer_by_account_id(
            account_id, page=page, page_size=page_size, request_options=request_options
        )
        return _response.data
