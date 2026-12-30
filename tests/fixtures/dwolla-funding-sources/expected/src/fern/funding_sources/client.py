

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.create_customer_funding_source import CreateCustomerFundingSource
from ..types.funding_source import FundingSource
from ..types.funding_sources import FundingSources
from ..types.on_demand_authorization import OnDemandAuthorization
from .raw_client import AsyncRawFundingSourcesClient, RawFundingSourcesClient
from .types.get_funding_source_balance_response import GetFundingSourceBalanceResponse
from .types.get_micro_deposits_response import GetMicroDepositsResponse
from .types.get_van_routing_response import GetVanRoutingResponse
from .types.initiate_or_verify_micro_deposits_request_body import InitiateOrVerifyMicroDepositsRequestBody
from .types.initiate_or_verify_micro_deposits_response import InitiateOrVerifyMicroDepositsResponse
from .types.update_or_remove_funding_source_request_body import UpdateOrRemoveFundingSourceRequestBody


OMIT = typing.cast(typing.Any, ...)


class FundingSourcesClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawFundingSourcesClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawFundingSourcesClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawFundingSourcesClient
        """
        return self._raw_client

    def list_customer_funding_sources(
        self, id: str, *, removed: typing.Optional[str] = None, request_options: typing.Optional[RequestOptions] = None
    ) -> FundingSources:
        """
        Returns all funding sources for a customer, including bank accounts, debit card funding sources, and Dwolla balance (verified customers only). Shows verification status, limited account details, and creation dates. Card funding sources include masked card information. Supports filtering to exclude removed funding sources using the removed parameter.

        Parameters
        ----------
        id : str
            Customer's unique identifier

        removed : typing.Optional[str]
            Filter removed funding sources. Boolean value. Defaults to `true`

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        FundingSources
            successful operation

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.funding_sources.list_customer_funding_sources(
            id="id",
        )
        """
        _response = self._raw_client.list_customer_funding_sources(id, removed=removed, request_options=request_options)
        return _response.data

    def create_customer_funding_source(
        self, id: str, *, request: CreateCustomerFundingSource, request_options: typing.Optional[RequestOptions] = None
    ) -> None:
        """
        Creates a bank account or debit card funding source for a customer. Supports multiple methods including manual entry with routing/account numbers, instant verification using existing open banking connections, debit card addition via Exchange, and virtual account numbers. Bank funding sources require verification before transfers can be initiated.

        Parameters
        ----------
        id : str
            Customer's unique identifier

        request : CreateCustomerFundingSource

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import (
            CreateCustomerBankFundingSourceWithAccountNumbers,
            CreateCustomerBankFundingSourceWithAccountNumbersBankAccountType,
            FernApi,
        )

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.funding_sources.create_customer_funding_source(
            id="id",
            request=CreateCustomerBankFundingSourceWithAccountNumbers(
                routing_number="222222226",
                account_number="123456789",
                bank_account_type=CreateCustomerBankFundingSourceWithAccountNumbersBankAccountType.CHECKING,
                name="Jane Doe's Checking",
            ),
        )
        """
        _response = self._raw_client.create_customer_funding_source(
            id, request=request, request_options=request_options
        )
        return _response.data

    def get_funding_source(self, id: str, *, request_options: typing.Optional[RequestOptions] = None) -> FundingSource:
        """
        Returns detailed information for a specific funding source, including its type, status, and verification details. Supports bank accounts (via Open Banking), debit card funding sources, and Dwolla balance (verified customers only). Debit card funding sources include masked card details such as brand, last four digits, expiration date, and cardholder name.

        Parameters
        ----------
        id : str
            Funding source unique identifier

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        FundingSource
            successful operation

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.funding_sources.get_funding_source(
            id="id",
        )
        """
        _response = self._raw_client.get_funding_source(id, request_options=request_options)
        return _response.data

    def update_or_remove_funding_source(
        self,
        id: str,
        *,
        request: UpdateOrRemoveFundingSourceRequestBody,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> typing.Dict[str, typing.Any]:
        """
        Updates a bank funding source's details or soft deletes it. When updating, you can change the name (any status) or modify routing/account numbers and account type (unverified status only). When removing, the funding source is soft deleted and can still be accessed but marked as removed.

        Parameters
        ----------
        id : str
            Funding source unique identifier

        request : UpdateOrRemoveFundingSourceRequestBody

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.Dict[str, typing.Any]
            successful operation

        Examples
        --------
        from fern import FernApi, UpdateUnverifiedBank

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.funding_sources.update_or_remove_funding_source(
            id="id",
            request=UpdateUnverifiedBank(
                name="Jane Doe’s Checking",
            ),
        )
        """
        _response = self._raw_client.update_or_remove_funding_source(
            id, request=request, request_options=request_options
        )
        return _response.data

    def get_micro_deposits(
        self, id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> GetMicroDepositsResponse:
        """
        Returns the status and details of micro-deposits for a funding source to check verification eligibility. Includes deposit status (pending, processed, failed), creation timestamp, and failure details with ACH return codes if deposits failed. Use this endpoint to determine when micro-deposits are ready for verification.

        Parameters
        ----------
        id : str
            The ID of the FS that previously had micro-deposits initiated

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        GetMicroDepositsResponse
            successful operation

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.funding_sources.get_micro_deposits(
            id="id",
        )
        """
        _response = self._raw_client.get_micro_deposits(id, request_options=request_options)
        return _response.data

    def initiate_or_verify_micro_deposits(
        self,
        id: str,
        *,
        request: InitiateOrVerifyMicroDepositsRequestBody,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> InitiateOrVerifyMicroDepositsResponse:
        """
        Handles micro-deposit bank verification process. Make a request without a request body to initiate two small deposits to the customer's bank account. Include deposit amounts to verify the received values and complete verification.

        Parameters
        ----------
        id : str
            The ID of the FS to initiate or verify micro-deposit

        request : InitiateOrVerifyMicroDepositsRequestBody

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        InitiateOrVerifyMicroDepositsResponse
            successful operation

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.funding_sources.initiate_or_verify_micro_deposits(
            id="id",
            request={"key": "value"},
        )
        """
        _response = self._raw_client.initiate_or_verify_micro_deposits(
            id, request=request, request_options=request_options
        )
        return _response.data

    def get_funding_source_balance(
        self, id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> GetFundingSourceBalanceResponse:
        """
        Returns the current balance for a specific funding source. For bank accounts, includes available and closing balances; for Dwolla balance, includes balance and total amounts; for settlement accounts (bankUsageType = card-network), includes available balance only. Supports bank accounts (via Open Banking), Dwolla balance (verified customers only), and settlement accounts for card network processing.

        Parameters
        ----------
        id : str
            ID of funding source to retrieve the balance for

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        GetFundingSourceBalanceResponse
            successful operation

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.funding_sources.get_funding_source_balance(
            id="id",
        )
        """
        _response = self._raw_client.get_funding_source_balance(id, request_options=request_options)
        return _response.data

    def get_van_routing(
        self, id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> GetVanRoutingResponse:
        """
        Returns the unique account and routing numbers for a Virtual Account Number (VAN) funding source. These numbers can be used by external systems to initiate ACH transactions that pull funds from or push funds to the associated Dwolla balance.

        Parameters
        ----------
        id : str
            ID of VAN funding source to retrieve ACH details

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        GetVanRoutingResponse
            successful operation

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.funding_sources.get_van_routing(
            id="id",
        )
        """
        _response = self._raw_client.get_van_routing(id, request_options=request_options)
        return _response.data

    def create_on_demand_transfer_authorization(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> OnDemandAuthorization:
        """
        Create an on-demand transfer authorization that allows Customers to pre-authorize variable amount ACH transfers from their bank account for future payments. This authorization is used when creating Customer funding sources to enable flexible payment processing. Returns UI text elements including authorization body text and button text for display in your application's bank account addition flow.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        OnDemandAuthorization
            Ok

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.funding_sources.create_on_demand_transfer_authorization()
        """
        _response = self._raw_client.create_on_demand_transfer_authorization(request_options=request_options)
        return _response.data


class AsyncFundingSourcesClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawFundingSourcesClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawFundingSourcesClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawFundingSourcesClient
        """
        return self._raw_client

    async def list_customer_funding_sources(
        self, id: str, *, removed: typing.Optional[str] = None, request_options: typing.Optional[RequestOptions] = None
    ) -> FundingSources:
        """
        Returns all funding sources for a customer, including bank accounts, debit card funding sources, and Dwolla balance (verified customers only). Shows verification status, limited account details, and creation dates. Card funding sources include masked card information. Supports filtering to exclude removed funding sources using the removed parameter.

        Parameters
        ----------
        id : str
            Customer's unique identifier

        removed : typing.Optional[str]
            Filter removed funding sources. Boolean value. Defaults to `true`

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        FundingSources
            successful operation

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.funding_sources.list_customer_funding_sources(
                id="id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.list_customer_funding_sources(
            id, removed=removed, request_options=request_options
        )
        return _response.data

    async def create_customer_funding_source(
        self, id: str, *, request: CreateCustomerFundingSource, request_options: typing.Optional[RequestOptions] = None
    ) -> None:
        """
        Creates a bank account or debit card funding source for a customer. Supports multiple methods including manual entry with routing/account numbers, instant verification using existing open banking connections, debit card addition via Exchange, and virtual account numbers. Bank funding sources require verification before transfers can be initiated.

        Parameters
        ----------
        id : str
            Customer's unique identifier

        request : CreateCustomerFundingSource

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        import asyncio

        from fern import (
            AsyncFernApi,
            CreateCustomerBankFundingSourceWithAccountNumbers,
            CreateCustomerBankFundingSourceWithAccountNumbersBankAccountType,
        )

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.funding_sources.create_customer_funding_source(
                id="id",
                request=CreateCustomerBankFundingSourceWithAccountNumbers(
                    routing_number="222222226",
                    account_number="123456789",
                    bank_account_type=CreateCustomerBankFundingSourceWithAccountNumbersBankAccountType.CHECKING,
                    name="Jane Doe's Checking",
                ),
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.create_customer_funding_source(
            id, request=request, request_options=request_options
        )
        return _response.data

    async def get_funding_source(
        self, id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> FundingSource:
        """
        Returns detailed information for a specific funding source, including its type, status, and verification details. Supports bank accounts (via Open Banking), debit card funding sources, and Dwolla balance (verified customers only). Debit card funding sources include masked card details such as brand, last four digits, expiration date, and cardholder name.

        Parameters
        ----------
        id : str
            Funding source unique identifier

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        FundingSource
            successful operation

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.funding_sources.get_funding_source(
                id="id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_funding_source(id, request_options=request_options)
        return _response.data

    async def update_or_remove_funding_source(
        self,
        id: str,
        *,
        request: UpdateOrRemoveFundingSourceRequestBody,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> typing.Dict[str, typing.Any]:
        """
        Updates a bank funding source's details or soft deletes it. When updating, you can change the name (any status) or modify routing/account numbers and account type (unverified status only). When removing, the funding source is soft deleted and can still be accessed but marked as removed.

        Parameters
        ----------
        id : str
            Funding source unique identifier

        request : UpdateOrRemoveFundingSourceRequestBody

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.Dict[str, typing.Any]
            successful operation

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi, UpdateUnverifiedBank

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.funding_sources.update_or_remove_funding_source(
                id="id",
                request=UpdateUnverifiedBank(
                    name="Jane Doe’s Checking",
                ),
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.update_or_remove_funding_source(
            id, request=request, request_options=request_options
        )
        return _response.data

    async def get_micro_deposits(
        self, id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> GetMicroDepositsResponse:
        """
        Returns the status and details of micro-deposits for a funding source to check verification eligibility. Includes deposit status (pending, processed, failed), creation timestamp, and failure details with ACH return codes if deposits failed. Use this endpoint to determine when micro-deposits are ready for verification.

        Parameters
        ----------
        id : str
            The ID of the FS that previously had micro-deposits initiated

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        GetMicroDepositsResponse
            successful operation

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.funding_sources.get_micro_deposits(
                id="id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_micro_deposits(id, request_options=request_options)
        return _response.data

    async def initiate_or_verify_micro_deposits(
        self,
        id: str,
        *,
        request: InitiateOrVerifyMicroDepositsRequestBody,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> InitiateOrVerifyMicroDepositsResponse:
        """
        Handles micro-deposit bank verification process. Make a request without a request body to initiate two small deposits to the customer's bank account. Include deposit amounts to verify the received values and complete verification.

        Parameters
        ----------
        id : str
            The ID of the FS to initiate or verify micro-deposit

        request : InitiateOrVerifyMicroDepositsRequestBody

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        InitiateOrVerifyMicroDepositsResponse
            successful operation

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.funding_sources.initiate_or_verify_micro_deposits(
                id="id",
                request={"key": "value"},
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.initiate_or_verify_micro_deposits(
            id, request=request, request_options=request_options
        )
        return _response.data

    async def get_funding_source_balance(
        self, id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> GetFundingSourceBalanceResponse:
        """
        Returns the current balance for a specific funding source. For bank accounts, includes available and closing balances; for Dwolla balance, includes balance and total amounts; for settlement accounts (bankUsageType = card-network), includes available balance only. Supports bank accounts (via Open Banking), Dwolla balance (verified customers only), and settlement accounts for card network processing.

        Parameters
        ----------
        id : str
            ID of funding source to retrieve the balance for

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        GetFundingSourceBalanceResponse
            successful operation

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.funding_sources.get_funding_source_balance(
                id="id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_funding_source_balance(id, request_options=request_options)
        return _response.data

    async def get_van_routing(
        self, id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> GetVanRoutingResponse:
        """
        Returns the unique account and routing numbers for a Virtual Account Number (VAN) funding source. These numbers can be used by external systems to initiate ACH transactions that pull funds from or push funds to the associated Dwolla balance.

        Parameters
        ----------
        id : str
            ID of VAN funding source to retrieve ACH details

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        GetVanRoutingResponse
            successful operation

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.funding_sources.get_van_routing(
                id="id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_van_routing(id, request_options=request_options)
        return _response.data

    async def create_on_demand_transfer_authorization(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> OnDemandAuthorization:
        """
        Create an on-demand transfer authorization that allows Customers to pre-authorize variable amount ACH transfers from their bank account for future payments. This authorization is used when creating Customer funding sources to enable flexible payment processing. Returns UI text elements including authorization body text and button text for display in your application's bank account addition flow.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        OnDemandAuthorization
            Ok

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.funding_sources.create_on_demand_transfer_authorization()


        asyncio.run(main())
        """
        _response = await self._raw_client.create_on_demand_transfer_authorization(request_options=request_options)
        return _response.data
