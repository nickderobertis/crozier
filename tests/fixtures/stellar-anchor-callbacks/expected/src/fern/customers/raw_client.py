

import datetime as dt
import typing
from json.decoder import JSONDecodeError

from ..core.api_error import ApiError
from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.http_response import AsyncHttpResponse, HttpResponse
from ..core.jsonable_encoder import encode_path_param
from ..core.parse_error import ParsingError
from ..core.pydantic_utilities import parse_obj_as
from ..core.request_options import RequestOptions
from ..errors.bad_request_error import BadRequestError
from ..errors.not_found_error import NotFoundError
from ..types.error import Error
from ..types.get_customer_response import GetCustomerResponse
from .types.get_customer_request_memo_type import GetCustomerRequestMemoType
from .types.put_customer_request_memo_type import PutCustomerRequestMemoType
from pydantic import ValidationError


OMIT = typing.cast(typing.Any, ...)


class RawCustomersClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._client_wrapper = client_wrapper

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
    ) -> HttpResponse[GetCustomerResponse]:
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
        HttpResponse[GetCustomerResponse]
            Valid request. Customer either already exists or the customer identified by the parameters is new and must
            provide the field values described in the response body. Response bodies are identical to the schema defined
            in [SEP-12](https://github.com/stellar/stellar-protocol/blob/master/ecosystem/sep-0012.md#customer-get).
        """
        _response = self._client_wrapper.httpx_client.request(
            "customer",
            method="GET",
            params={
                "id": id,
                "account": account,
                "memo": memo,
                "memo_type": memo_type,
                "type": type,
                "transaction_id": transaction_id,
                "lang": lang,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    GetCustomerResponse,
                    parse_obj_as(
                        type_=GetCustomerResponse,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            if _response.status_code == 400:
                raise BadRequestError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Any,
                        parse_obj_as(
                            type_=typing.Any,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 404:
                raise NotFoundError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        Error,
                        parse_obj_as(
                            type_=Error,
                            object_=_response.json(),
                        ),
                    ),
                )
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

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
    ) -> HttpResponse[GetCustomerResponse]:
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
        HttpResponse[GetCustomerResponse]
            Success.
        """
        _response = self._client_wrapper.httpx_client.request(
            "customer",
            method="PUT",
            json={
                "id": id,
                "account": account,
                "memo": memo,
                "memo_type": memo_type,
                "type": type,
                "transaction_id": transaction_id,
                "first_name": first_name,
                "last_name": last_name,
                "additional_name": additional_name,
                "address_country_code": address_country_code,
                "state_or_province": state_or_province,
                "city": city,
                "postal_code": postal_code,
                "address": address,
                "mobile_number": mobile_number,
                "email_address": email_address,
                "birth_date": birth_date,
                "birth_place": birth_place,
                "birth_country_code": birth_country_code,
                "bank_name": bank_name,
                "bank_account_number": bank_account_number,
                "bank_account_type": bank_account_type,
                "bank_number": bank_number,
                "bank_phone_number": bank_phone_number,
                "bank_branch_number": bank_branch_number,
                "external_transfer_memo": external_transfer_memo,
                "clabe_number": clabe_number,
                "cbu_alias": cbu_alias,
                "mobile_money_number": mobile_money_number,
                "mobile_money_provider": mobile_money_provider,
                "crypto_address": crypto_address,
                "crypto_memo": crypto_memo,
                "tax_id": tax_id,
                "tax_id_name": tax_id_name,
                "occupation": occupation,
                "employer_name": employer_name,
                "employer_address": employer_address,
                "language_code": language_code,
                "id_type": id_type,
                "id_country_code": id_country_code,
                "id_issue_date": id_issue_date,
                "id_expiration_date": id_expiration_date,
                "id_number": id_number,
                "ip_address": ip_address,
                "sex": sex,
                "referral_id": referral_id,
                "mobile_number_verification": mobile_number_verification,
                "email_address_verification": email_address_verification,
            },
            headers={
                "content-type": "application/json",
            },
            request_options=request_options,
            omit=OMIT,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    GetCustomerResponse,
                    parse_obj_as(
                        type_=GetCustomerResponse,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            if _response.status_code == 400:
                raise BadRequestError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Any,
                        parse_obj_as(
                            type_=typing.Any,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 404:
                raise NotFoundError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        Error,
                        parse_obj_as(
                            type_=Error,
                            object_=_response.json(),
                        ),
                    ),
                )
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    def del_customer(self, id: str, *, request_options: typing.Optional[RequestOptions] = None) -> HttpResponse[None]:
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
        HttpResponse[None]
        """
        _response = self._client_wrapper.httpx_client.request(
            f"customer/{encode_path_param(id)}",
            method="DELETE",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                return HttpResponse(response=_response, data=None)
            if _response.status_code == 404:
                raise NotFoundError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        Error,
                        parse_obj_as(
                            type_=Error,
                            object_=_response.json(),
                        ),
                    ),
                )
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)


class AsyncRawCustomersClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._client_wrapper = client_wrapper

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
    ) -> AsyncHttpResponse[GetCustomerResponse]:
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
        AsyncHttpResponse[GetCustomerResponse]
            Valid request. Customer either already exists or the customer identified by the parameters is new and must
            provide the field values described in the response body. Response bodies are identical to the schema defined
            in [SEP-12](https://github.com/stellar/stellar-protocol/blob/master/ecosystem/sep-0012.md#customer-get).
        """
        _response = await self._client_wrapper.httpx_client.request(
            "customer",
            method="GET",
            params={
                "id": id,
                "account": account,
                "memo": memo,
                "memo_type": memo_type,
                "type": type,
                "transaction_id": transaction_id,
                "lang": lang,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    GetCustomerResponse,
                    parse_obj_as(
                        type_=GetCustomerResponse,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            if _response.status_code == 400:
                raise BadRequestError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Any,
                        parse_obj_as(
                            type_=typing.Any,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 404:
                raise NotFoundError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        Error,
                        parse_obj_as(
                            type_=Error,
                            object_=_response.json(),
                        ),
                    ),
                )
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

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
    ) -> AsyncHttpResponse[GetCustomerResponse]:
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
        AsyncHttpResponse[GetCustomerResponse]
            Success.
        """
        _response = await self._client_wrapper.httpx_client.request(
            "customer",
            method="PUT",
            json={
                "id": id,
                "account": account,
                "memo": memo,
                "memo_type": memo_type,
                "type": type,
                "transaction_id": transaction_id,
                "first_name": first_name,
                "last_name": last_name,
                "additional_name": additional_name,
                "address_country_code": address_country_code,
                "state_or_province": state_or_province,
                "city": city,
                "postal_code": postal_code,
                "address": address,
                "mobile_number": mobile_number,
                "email_address": email_address,
                "birth_date": birth_date,
                "birth_place": birth_place,
                "birth_country_code": birth_country_code,
                "bank_name": bank_name,
                "bank_account_number": bank_account_number,
                "bank_account_type": bank_account_type,
                "bank_number": bank_number,
                "bank_phone_number": bank_phone_number,
                "bank_branch_number": bank_branch_number,
                "external_transfer_memo": external_transfer_memo,
                "clabe_number": clabe_number,
                "cbu_alias": cbu_alias,
                "mobile_money_number": mobile_money_number,
                "mobile_money_provider": mobile_money_provider,
                "crypto_address": crypto_address,
                "crypto_memo": crypto_memo,
                "tax_id": tax_id,
                "tax_id_name": tax_id_name,
                "occupation": occupation,
                "employer_name": employer_name,
                "employer_address": employer_address,
                "language_code": language_code,
                "id_type": id_type,
                "id_country_code": id_country_code,
                "id_issue_date": id_issue_date,
                "id_expiration_date": id_expiration_date,
                "id_number": id_number,
                "ip_address": ip_address,
                "sex": sex,
                "referral_id": referral_id,
                "mobile_number_verification": mobile_number_verification,
                "email_address_verification": email_address_verification,
            },
            headers={
                "content-type": "application/json",
            },
            request_options=request_options,
            omit=OMIT,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    GetCustomerResponse,
                    parse_obj_as(
                        type_=GetCustomerResponse,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            if _response.status_code == 400:
                raise BadRequestError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Any,
                        parse_obj_as(
                            type_=typing.Any,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 404:
                raise NotFoundError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        Error,
                        parse_obj_as(
                            type_=Error,
                            object_=_response.json(),
                        ),
                    ),
                )
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    async def del_customer(
        self, id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[None]:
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
        AsyncHttpResponse[None]
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"customer/{encode_path_param(id)}",
            method="DELETE",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                return AsyncHttpResponse(response=_response, data=None)
            if _response.status_code == 404:
                raise NotFoundError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        Error,
                        parse_obj_as(
                            type_=Error,
                            object_=_response.json(),
                        ),
                    ),
                )
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)
