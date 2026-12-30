

import typing
from json.decoder import JSONDecodeError

from ..core.api_error import ApiError
from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.http_response import AsyncHttpResponse, HttpResponse
from ..core.parse_error import ParsingError
from ..core.pydantic_utilities import parse_obj_as
from ..core.request_options import RequestOptions
from ..core.serialization import convert_and_respect_annotation_metadata
from ..types.ach_bank_account import AchBankAccount
from ..types.address import Address
from ..types.card_details import CardDetails
from ..types.payment_method import PaymentMethod
from .types.create_payment_method_request_type import CreatePaymentMethodRequestType
from pydantic import ValidationError


OMIT = typing.cast(typing.Any, ...)


class RawPaymentMethodsClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._client_wrapper = client_wrapper

    def create_payment_method(
        self,
        *,
        type: CreatePaymentMethodRequestType,
        customer_id: str,
        card: typing.Optional[CardDetails] = OMIT,
        ach_bank_account: typing.Optional[AchBankAccount] = OMIT,
        billing_address: typing.Optional[Address] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[PaymentMethod]:
        """
        Attaches a new payment method to a customer. Supports card, ACH bank account,
        and wire transfer instruments.

        Parameters
        ----------
        type : CreatePaymentMethodRequestType

        customer_id : str

        card : typing.Optional[CardDetails]

        ach_bank_account : typing.Optional[AchBankAccount]

        billing_address : typing.Optional[Address]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[PaymentMethod]
            Payment method created
        """
        _response = self._client_wrapper.httpx_client.request(
            "payment-methods",
            method="POST",
            json={
                "type": type,
                "customer_id": customer_id,
                "card": convert_and_respect_annotation_metadata(
                    object_=card, annotation=CardDetails, direction="write"
                ),
                "ach_bank_account": convert_and_respect_annotation_metadata(
                    object_=ach_bank_account, annotation=AchBankAccount, direction="write"
                ),
                "billing_address": convert_and_respect_annotation_metadata(
                    object_=billing_address, annotation=Address, direction="write"
                ),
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
                    PaymentMethod,
                    parse_obj_as(
                        type_=PaymentMethod,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)


class AsyncRawPaymentMethodsClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._client_wrapper = client_wrapper

    async def create_payment_method(
        self,
        *,
        type: CreatePaymentMethodRequestType,
        customer_id: str,
        card: typing.Optional[CardDetails] = OMIT,
        ach_bank_account: typing.Optional[AchBankAccount] = OMIT,
        billing_address: typing.Optional[Address] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[PaymentMethod]:
        """
        Attaches a new payment method to a customer. Supports card, ACH bank account,
        and wire transfer instruments.

        Parameters
        ----------
        type : CreatePaymentMethodRequestType

        customer_id : str

        card : typing.Optional[CardDetails]

        ach_bank_account : typing.Optional[AchBankAccount]

        billing_address : typing.Optional[Address]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[PaymentMethod]
            Payment method created
        """
        _response = await self._client_wrapper.httpx_client.request(
            "payment-methods",
            method="POST",
            json={
                "type": type,
                "customer_id": customer_id,
                "card": convert_and_respect_annotation_metadata(
                    object_=card, annotation=CardDetails, direction="write"
                ),
                "ach_bank_account": convert_and_respect_annotation_metadata(
                    object_=ach_bank_account, annotation=AchBankAccount, direction="write"
                ),
                "billing_address": convert_and_respect_annotation_metadata(
                    object_=billing_address, annotation=Address, direction="write"
                ),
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
                    PaymentMethod,
                    parse_obj_as(
                        type_=PaymentMethod,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)
