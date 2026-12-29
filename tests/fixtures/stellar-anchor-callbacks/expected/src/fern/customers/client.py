

import datetime as dt
import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.get_customer_response import GetCustomerResponse
from .raw_client import AsyncRawCustomersClient, RawCustomersClient
from .types.get_customer_request_memo_type import GetCustomerRequestMemoType
from .types.put_customer_request_memo_type import PutCustomerRequestMemoType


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

    def get_customer(
        self,
        *,
        id: typing.Optional[str] = None,
        account: typing.Optional[str] = None,
        memo: typing.Optional[str] = None,
        memo_type: typing.Optional[GetCustomerRequestMemoType] = None,
        type: typing.Optional[str] = None,
        transaction_id: typing.Optional[str] = None,
        lang: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> GetCustomerResponse:
        """
        The request and response for this endpoint is identical to the
        [`GET /customer`](https://github.com/stellar/stellar-protocol/blob/master/ecosystem/sep-0012.md#customer-get)
        request and response defined in SEP-12.

        This endpoint allows clients to:

          1. Fetch the fields the server requires in order to register a new customer via a SEP-12
        [`PUT /customer`](https://github.com/stellar/stellar-protocol/blob/master/ecosystem/sep-0012.md#customer-put) request

        If the server does not have a customer registered for the parameters sent in the request, it should return the
        fields required in the response. The same response should be returned when no parameters are sent.

          2. Check the status of a customer that may already be registered

        This allows clients to check whether the customers information was accepted, rejected, or still needs more info.
        If the server still needs more info, or the server needs updated information, it should return the fields required.

        Parameters
        ----------
        id : typing.Optional[str]
            The ID of the customer as returned in the response of a previous PUT request.

        account : typing.Optional[str]
            The Stellar or Muxed Account authenticated with the Platform via SEP-10.

        memo : typing.Optional[str]
            The memo value identifying a customer with a shared account, where the shared account is `account`.

        memo_type : typing.Optional[GetCustomerRequestMemoType]
            The type of memo used to identify a customer with a shared account.

        type : typing.Optional[str]
            The type of action the customer is being KYCd for. See the
            [Type Specification](https://github.com/stellar/stellar-protocol/blob/master/ecosystem/sep-0012.md#type-specification)
            documented in SEP-12.

        transaction_id : typing.Optional[str]
            The transaction id with which the customer's info is associated. When information from the customer depends on the
            transaction (e.g., more information is required for larger amounts)

        lang : typing.Optional[str]
            Defaults to `en`. Language code specified using ISO 639-1. Human readable descriptions, choices, and
            messages should be in this language.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        GetCustomerResponse
            Valid request. Customer either already exists or the customer identified by the parameters is new and must
            provide the field values described in the response body. Response bodies are identical to the schema defined
            in [SEP-12](https://github.com/stellar/stellar-protocol/blob/master/ecosystem/sep-0012.md#customer-get).

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.customers.get_customer()
        """
        _response = self._raw_client.get_customer(
            id=id,
            account=account,
            memo=memo,
            memo_type=memo_type,
            type=type,
            transaction_id=transaction_id,
            lang=lang,
            request_options=request_options,
        )
        return _response.data

    def put_customer(
        self,
        *,
        id: typing.Optional[str] = OMIT,
        account: typing.Optional[str] = OMIT,
        memo: typing.Optional[str] = OMIT,
        memo_type: typing.Optional[PutCustomerRequestMemoType] = OMIT,
        type: typing.Optional[str] = OMIT,
        transaction_id: typing.Optional[str] = OMIT,
        first_name: typing.Optional[str] = OMIT,
        last_name: typing.Optional[str] = OMIT,
        additional_name: typing.Optional[str] = OMIT,
        address_country_code: typing.Optional[str] = OMIT,
        state_or_province: typing.Optional[str] = OMIT,
        city: typing.Optional[str] = OMIT,
        postal_code: typing.Optional[str] = OMIT,
        address: typing.Optional[str] = OMIT,
        mobile_number: typing.Optional[str] = OMIT,
        email_address: typing.Optional[str] = OMIT,
        birth_date: typing.Optional[dt.date] = OMIT,
        birth_place: typing.Optional[str] = OMIT,
        birth_country_code: typing.Optional[str] = OMIT,
        bank_name: typing.Optional[str] = OMIT,
        bank_account_number: typing.Optional[str] = OMIT,
        bank_account_type: typing.Optional[str] = OMIT,
        bank_number: typing.Optional[str] = OMIT,
        bank_phone_number: typing.Optional[str] = OMIT,
        bank_branch_number: typing.Optional[str] = OMIT,
        external_transfer_memo: typing.Optional[str] = OMIT,
        clabe_number: typing.Optional[str] = OMIT,
        cbu_alias: typing.Optional[str] = OMIT,
        mobile_money_number: typing.Optional[str] = OMIT,
        mobile_money_provider: typing.Optional[str] = OMIT,
        crypto_address: typing.Optional[str] = OMIT,
        crypto_memo: typing.Optional[str] = OMIT,
        tax_id: typing.Optional[str] = OMIT,
        tax_id_name: typing.Optional[str] = OMIT,
        occupation: typing.Optional[str] = OMIT,
        employer_name: typing.Optional[str] = OMIT,
        employer_address: typing.Optional[str] = OMIT,
        language_code: typing.Optional[str] = OMIT,
        id_type: typing.Optional[str] = OMIT,
        id_country_code: typing.Optional[str] = OMIT,
        id_issue_date: typing.Optional[dt.date] = OMIT,
        id_expiration_date: typing.Optional[dt.date] = OMIT,
        id_number: typing.Optional[str] = OMIT,
        ip_address: typing.Optional[str] = OMIT,
        sex: typing.Optional[str] = OMIT,
        referral_id: typing.Optional[str] = OMIT,
        mobile_number_verification: typing.Optional[str] = OMIT,
        email_address_verification: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> GetCustomerResponse:
        """
        **The Anchor Platform does not persist any customer KYC data.**

        The request and response for this endpoint are identical to the
        [`PUT /customer`](https://github.com/stellar/stellar-protocol/blob/master/ecosystem/sep-0012.md#customer-put)
        request and response defined in SEP-12.

        Client applications make requests with the following request body, which is forwarded to the anchor. Anchors
        must validate and persist the data passed, and return the customer's `id`. Requests containing only string fields will
        be forwarded to the anchor as with the `application/json` content type. Requests containing
        binary fields will be forwarded to the anchor as with the `multipart/form-data` content type.

        Parameters
        ----------
        id : typing.Optional[str]
            The ID of the customer as returned in the response of a previous PUT request.

        account : typing.Optional[str]
            The Stellar or Muxed Account authenticated with the Platform via SEP-10.

        memo : typing.Optional[str]
            The memo value identifying a customer with a shared account, where the shared account is `account`.

        memo_type : typing.Optional[PutCustomerRequestMemoType]
            The type of memo used to identify a customer with a shared account.

        type : typing.Optional[str]
            The type of action the customer is being KYCd for.
            See the [Type Specification](https://github.com/stellar/stellar-protocol/blob/master/ecosystem/sep-0012.md#type-specification) documented in SEP-12 for more info.
            For SEP-31 you can define your own types in the assets configuration.
            For SEP-24 pre-defined value `sep24-customer` is used.

        transaction_id : typing.Optional[str]
            The transaction id with which the customer's info is associated. When information from the customer depends on the
            transaction (e.g., more information is required for larger amounts)

        first_name : typing.Optional[str]

        last_name : typing.Optional[str]

        additional_name : typing.Optional[str]

        address_country_code : typing.Optional[str]

        state_or_province : typing.Optional[str]

        city : typing.Optional[str]

        postal_code : typing.Optional[str]

        address : typing.Optional[str]

        mobile_number : typing.Optional[str]

        email_address : typing.Optional[str]

        birth_date : typing.Optional[dt.date]

        birth_place : typing.Optional[str]

        birth_country_code : typing.Optional[str]

        bank_name : typing.Optional[str]

        bank_account_number : typing.Optional[str]

        bank_account_type : typing.Optional[str]

        bank_number : typing.Optional[str]

        bank_phone_number : typing.Optional[str]

        bank_branch_number : typing.Optional[str]

        external_transfer_memo : typing.Optional[str]

        clabe_number : typing.Optional[str]

        cbu_alias : typing.Optional[str]

        mobile_money_number : typing.Optional[str]

        mobile_money_provider : typing.Optional[str]

        crypto_address : typing.Optional[str]

        crypto_memo : typing.Optional[str]
            Deprecated. Use `external_transfer_memo` instead.

        tax_id : typing.Optional[str]

        tax_id_name : typing.Optional[str]

        occupation : typing.Optional[str]

        employer_name : typing.Optional[str]

        employer_address : typing.Optional[str]

        language_code : typing.Optional[str]

        id_type : typing.Optional[str]

        id_country_code : typing.Optional[str]

        id_issue_date : typing.Optional[dt.date]

        id_expiration_date : typing.Optional[dt.date]

        id_number : typing.Optional[str]

        ip_address : typing.Optional[str]

        sex : typing.Optional[str]

        referral_id : typing.Optional[str]

        mobile_number_verification : typing.Optional[str]

        email_address_verification : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        GetCustomerResponse
            Success.

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.customers.put_customer()
        """
        _response = self._raw_client.put_customer(
            id=id,
            account=account,
            memo=memo,
            memo_type=memo_type,
            type=type,
            transaction_id=transaction_id,
            first_name=first_name,
            last_name=last_name,
            additional_name=additional_name,
            address_country_code=address_country_code,
            state_or_province=state_or_province,
            city=city,
            postal_code=postal_code,
            address=address,
            mobile_number=mobile_number,
            email_address=email_address,
            birth_date=birth_date,
            birth_place=birth_place,
            birth_country_code=birth_country_code,
            bank_name=bank_name,
            bank_account_number=bank_account_number,
            bank_account_type=bank_account_type,
            bank_number=bank_number,
            bank_phone_number=bank_phone_number,
            bank_branch_number=bank_branch_number,
            external_transfer_memo=external_transfer_memo,
            clabe_number=clabe_number,
            cbu_alias=cbu_alias,
            mobile_money_number=mobile_money_number,
            mobile_money_provider=mobile_money_provider,
            crypto_address=crypto_address,
            crypto_memo=crypto_memo,
            tax_id=tax_id,
            tax_id_name=tax_id_name,
            occupation=occupation,
            employer_name=employer_name,
            employer_address=employer_address,
            language_code=language_code,
            id_type=id_type,
            id_country_code=id_country_code,
            id_issue_date=id_issue_date,
            id_expiration_date=id_expiration_date,
            id_number=id_number,
            ip_address=ip_address,
            sex=sex,
            referral_id=referral_id,
            mobile_number_verification=mobile_number_verification,
            email_address_verification=email_address_verification,
            request_options=request_options,
        )
        return _response.data

    def del_customer(self, id: str, *, request_options: typing.Optional[RequestOptions] = None) -> None:
        """
        The request for this endpoint is identical to the
        [`DELETE /customer`](https://github.com/stellar/stellar-protocol/blob/master/ecosystem/sep-0012.md#customer-delete)
        request defined in SEP-12.

        Delete the customer's data or queue the customers data for deletion.

        Parameters
        ----------
        id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.customers.del_customer(
            id="id",
        )
        """
        _response = self._raw_client.del_customer(id, request_options=request_options)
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

    async def get_customer(
        self,
        *,
        id: typing.Optional[str] = None,
        account: typing.Optional[str] = None,
        memo: typing.Optional[str] = None,
        memo_type: typing.Optional[GetCustomerRequestMemoType] = None,
        type: typing.Optional[str] = None,
        transaction_id: typing.Optional[str] = None,
        lang: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> GetCustomerResponse:
        """
        The request and response for this endpoint is identical to the
        [`GET /customer`](https://github.com/stellar/stellar-protocol/blob/master/ecosystem/sep-0012.md#customer-get)
        request and response defined in SEP-12.

        This endpoint allows clients to:

          1. Fetch the fields the server requires in order to register a new customer via a SEP-12
        [`PUT /customer`](https://github.com/stellar/stellar-protocol/blob/master/ecosystem/sep-0012.md#customer-put) request

        If the server does not have a customer registered for the parameters sent in the request, it should return the
        fields required in the response. The same response should be returned when no parameters are sent.

          2. Check the status of a customer that may already be registered

        This allows clients to check whether the customers information was accepted, rejected, or still needs more info.
        If the server still needs more info, or the server needs updated information, it should return the fields required.

        Parameters
        ----------
        id : typing.Optional[str]
            The ID of the customer as returned in the response of a previous PUT request.

        account : typing.Optional[str]
            The Stellar or Muxed Account authenticated with the Platform via SEP-10.

        memo : typing.Optional[str]
            The memo value identifying a customer with a shared account, where the shared account is `account`.

        memo_type : typing.Optional[GetCustomerRequestMemoType]
            The type of memo used to identify a customer with a shared account.

        type : typing.Optional[str]
            The type of action the customer is being KYCd for. See the
            [Type Specification](https://github.com/stellar/stellar-protocol/blob/master/ecosystem/sep-0012.md#type-specification)
            documented in SEP-12.

        transaction_id : typing.Optional[str]
            The transaction id with which the customer's info is associated. When information from the customer depends on the
            transaction (e.g., more information is required for larger amounts)

        lang : typing.Optional[str]
            Defaults to `en`. Language code specified using ISO 639-1. Human readable descriptions, choices, and
            messages should be in this language.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        GetCustomerResponse
            Valid request. Customer either already exists or the customer identified by the parameters is new and must
            provide the field values described in the response body. Response bodies are identical to the schema defined
            in [SEP-12](https://github.com/stellar/stellar-protocol/blob/master/ecosystem/sep-0012.md#customer-get).

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.customers.get_customer()


        asyncio.run(main())
        """
        _response = await self._raw_client.get_customer(
            id=id,
            account=account,
            memo=memo,
            memo_type=memo_type,
            type=type,
            transaction_id=transaction_id,
            lang=lang,
            request_options=request_options,
        )
        return _response.data

    async def put_customer(
        self,
        *,
        id: typing.Optional[str] = OMIT,
        account: typing.Optional[str] = OMIT,
        memo: typing.Optional[str] = OMIT,
        memo_type: typing.Optional[PutCustomerRequestMemoType] = OMIT,
        type: typing.Optional[str] = OMIT,
        transaction_id: typing.Optional[str] = OMIT,
        first_name: typing.Optional[str] = OMIT,
        last_name: typing.Optional[str] = OMIT,
        additional_name: typing.Optional[str] = OMIT,
        address_country_code: typing.Optional[str] = OMIT,
        state_or_province: typing.Optional[str] = OMIT,
        city: typing.Optional[str] = OMIT,
        postal_code: typing.Optional[str] = OMIT,
        address: typing.Optional[str] = OMIT,
        mobile_number: typing.Optional[str] = OMIT,
        email_address: typing.Optional[str] = OMIT,
        birth_date: typing.Optional[dt.date] = OMIT,
        birth_place: typing.Optional[str] = OMIT,
        birth_country_code: typing.Optional[str] = OMIT,
        bank_name: typing.Optional[str] = OMIT,
        bank_account_number: typing.Optional[str] = OMIT,
        bank_account_type: typing.Optional[str] = OMIT,
        bank_number: typing.Optional[str] = OMIT,
        bank_phone_number: typing.Optional[str] = OMIT,
        bank_branch_number: typing.Optional[str] = OMIT,
        external_transfer_memo: typing.Optional[str] = OMIT,
        clabe_number: typing.Optional[str] = OMIT,
        cbu_alias: typing.Optional[str] = OMIT,
        mobile_money_number: typing.Optional[str] = OMIT,
        mobile_money_provider: typing.Optional[str] = OMIT,
        crypto_address: typing.Optional[str] = OMIT,
        crypto_memo: typing.Optional[str] = OMIT,
        tax_id: typing.Optional[str] = OMIT,
        tax_id_name: typing.Optional[str] = OMIT,
        occupation: typing.Optional[str] = OMIT,
        employer_name: typing.Optional[str] = OMIT,
        employer_address: typing.Optional[str] = OMIT,
        language_code: typing.Optional[str] = OMIT,
        id_type: typing.Optional[str] = OMIT,
        id_country_code: typing.Optional[str] = OMIT,
        id_issue_date: typing.Optional[dt.date] = OMIT,
        id_expiration_date: typing.Optional[dt.date] = OMIT,
        id_number: typing.Optional[str] = OMIT,
        ip_address: typing.Optional[str] = OMIT,
        sex: typing.Optional[str] = OMIT,
        referral_id: typing.Optional[str] = OMIT,
        mobile_number_verification: typing.Optional[str] = OMIT,
        email_address_verification: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> GetCustomerResponse:
        """
        **The Anchor Platform does not persist any customer KYC data.**

        The request and response for this endpoint are identical to the
        [`PUT /customer`](https://github.com/stellar/stellar-protocol/blob/master/ecosystem/sep-0012.md#customer-put)
        request and response defined in SEP-12.

        Client applications make requests with the following request body, which is forwarded to the anchor. Anchors
        must validate and persist the data passed, and return the customer's `id`. Requests containing only string fields will
        be forwarded to the anchor as with the `application/json` content type. Requests containing
        binary fields will be forwarded to the anchor as with the `multipart/form-data` content type.

        Parameters
        ----------
        id : typing.Optional[str]
            The ID of the customer as returned in the response of a previous PUT request.

        account : typing.Optional[str]
            The Stellar or Muxed Account authenticated with the Platform via SEP-10.

        memo : typing.Optional[str]
            The memo value identifying a customer with a shared account, where the shared account is `account`.

        memo_type : typing.Optional[PutCustomerRequestMemoType]
            The type of memo used to identify a customer with a shared account.

        type : typing.Optional[str]
            The type of action the customer is being KYCd for.
            See the [Type Specification](https://github.com/stellar/stellar-protocol/blob/master/ecosystem/sep-0012.md#type-specification) documented in SEP-12 for more info.
            For SEP-31 you can define your own types in the assets configuration.
            For SEP-24 pre-defined value `sep24-customer` is used.

        transaction_id : typing.Optional[str]
            The transaction id with which the customer's info is associated. When information from the customer depends on the
            transaction (e.g., more information is required for larger amounts)

        first_name : typing.Optional[str]

        last_name : typing.Optional[str]

        additional_name : typing.Optional[str]

        address_country_code : typing.Optional[str]

        state_or_province : typing.Optional[str]

        city : typing.Optional[str]

        postal_code : typing.Optional[str]

        address : typing.Optional[str]

        mobile_number : typing.Optional[str]

        email_address : typing.Optional[str]

        birth_date : typing.Optional[dt.date]

        birth_place : typing.Optional[str]

        birth_country_code : typing.Optional[str]

        bank_name : typing.Optional[str]

        bank_account_number : typing.Optional[str]

        bank_account_type : typing.Optional[str]

        bank_number : typing.Optional[str]

        bank_phone_number : typing.Optional[str]

        bank_branch_number : typing.Optional[str]

        external_transfer_memo : typing.Optional[str]

        clabe_number : typing.Optional[str]

        cbu_alias : typing.Optional[str]

        mobile_money_number : typing.Optional[str]

        mobile_money_provider : typing.Optional[str]

        crypto_address : typing.Optional[str]

        crypto_memo : typing.Optional[str]
            Deprecated. Use `external_transfer_memo` instead.

        tax_id : typing.Optional[str]

        tax_id_name : typing.Optional[str]

        occupation : typing.Optional[str]

        employer_name : typing.Optional[str]

        employer_address : typing.Optional[str]

        language_code : typing.Optional[str]

        id_type : typing.Optional[str]

        id_country_code : typing.Optional[str]

        id_issue_date : typing.Optional[dt.date]

        id_expiration_date : typing.Optional[dt.date]

        id_number : typing.Optional[str]

        ip_address : typing.Optional[str]

        sex : typing.Optional[str]

        referral_id : typing.Optional[str]

        mobile_number_verification : typing.Optional[str]

        email_address_verification : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        GetCustomerResponse
            Success.

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.customers.put_customer()


        asyncio.run(main())
        """
        _response = await self._raw_client.put_customer(
            id=id,
            account=account,
            memo=memo,
            memo_type=memo_type,
            type=type,
            transaction_id=transaction_id,
            first_name=first_name,
            last_name=last_name,
            additional_name=additional_name,
            address_country_code=address_country_code,
            state_or_province=state_or_province,
            city=city,
            postal_code=postal_code,
            address=address,
            mobile_number=mobile_number,
            email_address=email_address,
            birth_date=birth_date,
            birth_place=birth_place,
            birth_country_code=birth_country_code,
            bank_name=bank_name,
            bank_account_number=bank_account_number,
            bank_account_type=bank_account_type,
            bank_number=bank_number,
            bank_phone_number=bank_phone_number,
            bank_branch_number=bank_branch_number,
            external_transfer_memo=external_transfer_memo,
            clabe_number=clabe_number,
            cbu_alias=cbu_alias,
            mobile_money_number=mobile_money_number,
            mobile_money_provider=mobile_money_provider,
            crypto_address=crypto_address,
            crypto_memo=crypto_memo,
            tax_id=tax_id,
            tax_id_name=tax_id_name,
            occupation=occupation,
            employer_name=employer_name,
            employer_address=employer_address,
            language_code=language_code,
            id_type=id_type,
            id_country_code=id_country_code,
            id_issue_date=id_issue_date,
            id_expiration_date=id_expiration_date,
            id_number=id_number,
            ip_address=ip_address,
            sex=sex,
            referral_id=referral_id,
            mobile_number_verification=mobile_number_verification,
            email_address_verification=email_address_verification,
            request_options=request_options,
        )
        return _response.data

    async def del_customer(self, id: str, *, request_options: typing.Optional[RequestOptions] = None) -> None:
        """
        The request for this endpoint is identical to the
        [`DELETE /customer`](https://github.com/stellar/stellar-protocol/blob/master/ecosystem/sep-0012.md#customer-delete)
        request defined in SEP-12.

        Delete the customer's data or queue the customers data for deletion.

        Parameters
        ----------
        id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.customers.del_customer(
                id="id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.del_customer(id, request_options=request_options)
        return _response.data
