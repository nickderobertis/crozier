

import datetime as dt
import typing
from json.decoder import JSONDecodeError

from ..core.api_error import ApiError
from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.datetime_utils import serialize_datetime
from ..core.http_response import AsyncHttpResponse, HttpResponse
from ..core.jsonable_encoder import encode_path_param
from ..core.parse_error import ParsingError
from ..core.pydantic_utilities import parse_obj_as
from ..core.request_options import RequestOptions
from ..core.serialization import convert_and_respect_annotation_metadata
from ..errors.bad_request_error import BadRequestError
from ..errors.conflict_error import ConflictError
from ..errors.not_found_error import NotFoundError
from ..errors.payment_required_error import PaymentRequiredError
from ..errors.too_many_requests_error import TooManyRequestsError
from ..errors.unauthorized_error import UnauthorizedError
from ..errors.unprocessable_entity_error import UnprocessableEntityError
from ..types.ach_details import AchDetails
from ..types.charge import Charge
from ..types.charge_list import ChargeList
from ..types.error import Error
from ..types.three_d_secure_request import ThreeDSecureRequest
from .types.cancel_charge_request_reason import CancelChargeRequestReason
from .types.create_charge_request_capture_method import CreateChargeRequestCaptureMethod
from .types.create_charge_request_currency import CreateChargeRequestCurrency
from .types.create_charge_request_rail import CreateChargeRequestRail
from .types.list_charges_request_status import ListChargesRequestStatus
from pydantic import ValidationError


OMIT = typing.cast(typing.Any, ...)


class RawChargesClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._client_wrapper = client_wrapper

    def list_charges(
        self,
        *,
        limit: typing.Optional[int] = None,
        starting_after: typing.Optional[str] = None,
        ending_before: typing.Optional[str] = None,
        status: typing.Optional[ListChargesRequestStatus] = None,
        customer_id: typing.Optional[str] = None,
        created_gte: typing.Optional[dt.datetime] = None,
        created_lte: typing.Optional[dt.datetime] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[ChargeList]:
        """
        Returns a paginated list of charges, sorted by creation date (newest first).

        Parameters
        ----------
        limit : typing.Optional[int]
            Number of results per page (1-100)

        starting_after : typing.Optional[str]
            Cursor for forward pagination. Pass the `id` of the last item in the previous page.

        ending_before : typing.Optional[str]
            Cursor for backward pagination.

        status : typing.Optional[ListChargesRequestStatus]
            Filter by charge status

        customer_id : typing.Optional[str]
            Filter by customer

        created_gte : typing.Optional[dt.datetime]
            Filter: created at or after this timestamp (ISO 8601)

        created_lte : typing.Optional[dt.datetime]
            Filter: created at or before this timestamp (ISO 8601)

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[ChargeList]
            Paginated list of charges
        """
        _response = self._client_wrapper.httpx_client.request(
            "charges",
            method="GET",
            params={
                "limit": limit,
                "starting_after": starting_after,
                "ending_before": ending_before,
                "status": status,
                "customer_id": customer_id,
                "created[gte]": serialize_datetime(created_gte) if created_gte is not None else None,
                "created[lte]": serialize_datetime(created_lte) if created_lte is not None else None,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    ChargeList,
                    parse_obj_as(
                        type_=ChargeList,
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

    def create_charge(
        self,
        *,
        amount: int,
        currency: CreateChargeRequestCurrency,
        payment_method_id: str,
        idempotency_key: typing.Optional[str] = None,
        customer_id: typing.Optional[str] = OMIT,
        description: typing.Optional[str] = OMIT,
        rail: typing.Optional[CreateChargeRequestRail] = OMIT,
        capture_method: typing.Optional[CreateChargeRequestCaptureMethod] = OMIT,
        ach_details: typing.Optional[AchDetails] = OMIT,
        three_d_secure: typing.Optional[ThreeDSecureRequest] = OMIT,
        metadata: typing.Optional[typing.Dict[str, str]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[Charge]:
        """
        Initiate a payment charge against a customer's payment method.

        Charges are processed asynchronously for ACH and wire rails, and synchronously
        for card and RTP/FedNow rails. Use webhooks or polling to track status changes.

        Parameters
        ----------
        amount : int
            Amount in the smallest currency unit (e.g., cents for USD). $50.00 = 5000.

        currency : CreateChargeRequestCurrency
            Three-letter ISO 4217 currency code

        payment_method_id : str
            ID of the payment method to charge

        idempotency_key : typing.Optional[str]
            Unique key to ensure idempotent requests. Use a UUID v4.
            Requests with the same key within 24 hours return the cached response.

        customer_id : typing.Optional[str]
            ID of the customer (required if payment method is not tokenized)

        description : typing.Optional[str]
            Arbitrary description for your records

        rail : typing.Optional[CreateChargeRequestRail]
            Payment rail. Auto-detected from payment method if omitted.

        capture_method : typing.Optional[CreateChargeRequestCaptureMethod]
            `automatic` — Charge is captured immediately.
            `manual` — Authorize only; call `/charges/{id}/capture` to capture.

        ach_details : typing.Optional[AchDetails]

        three_d_secure : typing.Optional[ThreeDSecureRequest]

        metadata : typing.Optional[typing.Dict[str, str]]
            Up to 20 key-value pairs for your use. Keys max 40 chars, values max 500 chars.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[Charge]
            Charge created
        """
        _response = self._client_wrapper.httpx_client.request(
            "charges",
            method="POST",
            json={
                "amount": amount,
                "currency": currency,
                "payment_method_id": payment_method_id,
                "customer_id": customer_id,
                "description": description,
                "rail": rail,
                "capture_method": capture_method,
                "ach_details": convert_and_respect_annotation_metadata(
                    object_=ach_details, annotation=AchDetails, direction="write"
                ),
                "three_d_secure": convert_and_respect_annotation_metadata(
                    object_=three_d_secure, annotation=ThreeDSecureRequest, direction="write"
                ),
                "metadata": metadata,
            },
            headers={
                "content-type": "application/json",
                "Idempotency-Key": str(idempotency_key) if idempotency_key is not None else None,
            },
            request_options=request_options,
            omit=OMIT,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    Charge,
                    parse_obj_as(
                        type_=Charge,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            if _response.status_code == 400:
                raise BadRequestError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        Error,
                        parse_obj_as(
                            type_=Error,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 401:
                raise UnauthorizedError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        Error,
                        parse_obj_as(
                            type_=Error,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 402:
                raise PaymentRequiredError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        Error,
                        parse_obj_as(
                            type_=Error,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 409:
                raise ConflictError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        Error,
                        parse_obj_as(
                            type_=Error,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 422:
                raise UnprocessableEntityError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        Error,
                        parse_obj_as(
                            type_=Error,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 429:
                raise TooManyRequestsError(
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

    def get_charge(
        self, charge_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[Charge]:
        """
        Retrieves the details of an existing charge by its unique identifier.

        Parameters
        ----------
        charge_id : str
            Unique identifier for the charge

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[Charge]
            Charge details
        """
        _response = self._client_wrapper.httpx_client.request(
            f"charges/{encode_path_param(charge_id)}",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    Charge,
                    parse_obj_as(
                        type_=Charge,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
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

    def capture_charge(
        self,
        charge_id: str,
        *,
        amount: typing.Optional[int] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[Charge]:
        """
        Captures a previously authorized charge. Only applicable when `capture_method`
        was set to `manual` during charge creation. Must be captured within 7 days
        of authorization, or the authorization expires.

        Parameters
        ----------
        charge_id : str
            Unique identifier for the charge

        amount : typing.Optional[int]
            Amount to capture in the smallest currency unit (e.g., cents).
            Must be less than or equal to the authorized amount.
            If omitted, the full authorized amount is captured.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[Charge]
            Charge captured
        """
        _response = self._client_wrapper.httpx_client.request(
            f"charges/{encode_path_param(charge_id)}/capture",
            method="POST",
            json={
                "amount": amount,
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
                    Charge,
                    parse_obj_as(
                        type_=Charge,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            if _response.status_code == 400:
                raise BadRequestError(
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

    def cancel_charge(
        self,
        charge_id: str,
        *,
        reason: typing.Optional[CancelChargeRequestReason] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[Charge]:
        """
        Cancels a charge that has not yet been captured or settled.
        For ACH charges, cancellation is only possible before the batch
        submission window closes (typically 4:00 PM ET).

        Parameters
        ----------
        charge_id : str
            Unique identifier for the charge

        reason : typing.Optional[CancelChargeRequestReason]
            Reason for cancellation

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[Charge]
            Charge canceled
        """
        _response = self._client_wrapper.httpx_client.request(
            f"charges/{encode_path_param(charge_id)}/cancel",
            method="POST",
            json={
                "reason": reason,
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
                    Charge,
                    parse_obj_as(
                        type_=Charge,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            if _response.status_code == 400:
                raise BadRequestError(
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


class AsyncRawChargesClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._client_wrapper = client_wrapper

    async def list_charges(
        self,
        *,
        limit: typing.Optional[int] = None,
        starting_after: typing.Optional[str] = None,
        ending_before: typing.Optional[str] = None,
        status: typing.Optional[ListChargesRequestStatus] = None,
        customer_id: typing.Optional[str] = None,
        created_gte: typing.Optional[dt.datetime] = None,
        created_lte: typing.Optional[dt.datetime] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[ChargeList]:
        """
        Returns a paginated list of charges, sorted by creation date (newest first).

        Parameters
        ----------
        limit : typing.Optional[int]
            Number of results per page (1-100)

        starting_after : typing.Optional[str]
            Cursor for forward pagination. Pass the `id` of the last item in the previous page.

        ending_before : typing.Optional[str]
            Cursor for backward pagination.

        status : typing.Optional[ListChargesRequestStatus]
            Filter by charge status

        customer_id : typing.Optional[str]
            Filter by customer

        created_gte : typing.Optional[dt.datetime]
            Filter: created at or after this timestamp (ISO 8601)

        created_lte : typing.Optional[dt.datetime]
            Filter: created at or before this timestamp (ISO 8601)

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[ChargeList]
            Paginated list of charges
        """
        _response = await self._client_wrapper.httpx_client.request(
            "charges",
            method="GET",
            params={
                "limit": limit,
                "starting_after": starting_after,
                "ending_before": ending_before,
                "status": status,
                "customer_id": customer_id,
                "created[gte]": serialize_datetime(created_gte) if created_gte is not None else None,
                "created[lte]": serialize_datetime(created_lte) if created_lte is not None else None,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    ChargeList,
                    parse_obj_as(
                        type_=ChargeList,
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

    async def create_charge(
        self,
        *,
        amount: int,
        currency: CreateChargeRequestCurrency,
        payment_method_id: str,
        idempotency_key: typing.Optional[str] = None,
        customer_id: typing.Optional[str] = OMIT,
        description: typing.Optional[str] = OMIT,
        rail: typing.Optional[CreateChargeRequestRail] = OMIT,
        capture_method: typing.Optional[CreateChargeRequestCaptureMethod] = OMIT,
        ach_details: typing.Optional[AchDetails] = OMIT,
        three_d_secure: typing.Optional[ThreeDSecureRequest] = OMIT,
        metadata: typing.Optional[typing.Dict[str, str]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[Charge]:
        """
        Initiate a payment charge against a customer's payment method.

        Charges are processed asynchronously for ACH and wire rails, and synchronously
        for card and RTP/FedNow rails. Use webhooks or polling to track status changes.

        Parameters
        ----------
        amount : int
            Amount in the smallest currency unit (e.g., cents for USD). $50.00 = 5000.

        currency : CreateChargeRequestCurrency
            Three-letter ISO 4217 currency code

        payment_method_id : str
            ID of the payment method to charge

        idempotency_key : typing.Optional[str]
            Unique key to ensure idempotent requests. Use a UUID v4.
            Requests with the same key within 24 hours return the cached response.

        customer_id : typing.Optional[str]
            ID of the customer (required if payment method is not tokenized)

        description : typing.Optional[str]
            Arbitrary description for your records

        rail : typing.Optional[CreateChargeRequestRail]
            Payment rail. Auto-detected from payment method if omitted.

        capture_method : typing.Optional[CreateChargeRequestCaptureMethod]
            `automatic` — Charge is captured immediately.
            `manual` — Authorize only; call `/charges/{id}/capture` to capture.

        ach_details : typing.Optional[AchDetails]

        three_d_secure : typing.Optional[ThreeDSecureRequest]

        metadata : typing.Optional[typing.Dict[str, str]]
            Up to 20 key-value pairs for your use. Keys max 40 chars, values max 500 chars.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[Charge]
            Charge created
        """
        _response = await self._client_wrapper.httpx_client.request(
            "charges",
            method="POST",
            json={
                "amount": amount,
                "currency": currency,
                "payment_method_id": payment_method_id,
                "customer_id": customer_id,
                "description": description,
                "rail": rail,
                "capture_method": capture_method,
                "ach_details": convert_and_respect_annotation_metadata(
                    object_=ach_details, annotation=AchDetails, direction="write"
                ),
                "three_d_secure": convert_and_respect_annotation_metadata(
                    object_=three_d_secure, annotation=ThreeDSecureRequest, direction="write"
                ),
                "metadata": metadata,
            },
            headers={
                "content-type": "application/json",
                "Idempotency-Key": str(idempotency_key) if idempotency_key is not None else None,
            },
            request_options=request_options,
            omit=OMIT,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    Charge,
                    parse_obj_as(
                        type_=Charge,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            if _response.status_code == 400:
                raise BadRequestError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        Error,
                        parse_obj_as(
                            type_=Error,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 401:
                raise UnauthorizedError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        Error,
                        parse_obj_as(
                            type_=Error,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 402:
                raise PaymentRequiredError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        Error,
                        parse_obj_as(
                            type_=Error,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 409:
                raise ConflictError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        Error,
                        parse_obj_as(
                            type_=Error,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 422:
                raise UnprocessableEntityError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        Error,
                        parse_obj_as(
                            type_=Error,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 429:
                raise TooManyRequestsError(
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

    async def get_charge(
        self, charge_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[Charge]:
        """
        Retrieves the details of an existing charge by its unique identifier.

        Parameters
        ----------
        charge_id : str
            Unique identifier for the charge

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[Charge]
            Charge details
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"charges/{encode_path_param(charge_id)}",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    Charge,
                    parse_obj_as(
                        type_=Charge,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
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

    async def capture_charge(
        self,
        charge_id: str,
        *,
        amount: typing.Optional[int] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[Charge]:
        """
        Captures a previously authorized charge. Only applicable when `capture_method`
        was set to `manual` during charge creation. Must be captured within 7 days
        of authorization, or the authorization expires.

        Parameters
        ----------
        charge_id : str
            Unique identifier for the charge

        amount : typing.Optional[int]
            Amount to capture in the smallest currency unit (e.g., cents).
            Must be less than or equal to the authorized amount.
            If omitted, the full authorized amount is captured.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[Charge]
            Charge captured
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"charges/{encode_path_param(charge_id)}/capture",
            method="POST",
            json={
                "amount": amount,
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
                    Charge,
                    parse_obj_as(
                        type_=Charge,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            if _response.status_code == 400:
                raise BadRequestError(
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

    async def cancel_charge(
        self,
        charge_id: str,
        *,
        reason: typing.Optional[CancelChargeRequestReason] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[Charge]:
        """
        Cancels a charge that has not yet been captured or settled.
        For ACH charges, cancellation is only possible before the batch
        submission window closes (typically 4:00 PM ET).

        Parameters
        ----------
        charge_id : str
            Unique identifier for the charge

        reason : typing.Optional[CancelChargeRequestReason]
            Reason for cancellation

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[Charge]
            Charge canceled
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"charges/{encode_path_param(charge_id)}/cancel",
            method="POST",
            json={
                "reason": reason,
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
                    Charge,
                    parse_obj_as(
                        type_=Charge,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            if _response.status_code == 400:
                raise BadRequestError(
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
