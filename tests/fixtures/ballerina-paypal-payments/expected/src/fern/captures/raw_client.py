

import typing
from json.decoder import JSONDecodeError

from ..core.api_error import ApiError
from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.http_response import AsyncHttpResponse, HttpResponse
from ..core.jsonable_encoder import encode_path_param
from ..core.parse_error import ParsingError
from ..core.pydantic_utilities import parse_obj_as
from ..core.request_options import RequestOptions
from ..core.serialization import convert_and_respect_annotation_metadata
from ..errors.bad_request_error import BadRequestError
from ..errors.conflict_error import ConflictError
from ..errors.forbidden_error import ForbiddenError
from ..errors.internal_server_error import InternalServerError
from ..errors.not_found_error import NotFoundError
from ..errors.unauthorized_error import UnauthorizedError
from ..errors.unprocessable_entity_error import UnprocessableEntityError
from ..types.capture2 import Capture2
from ..types.inline_response403 import InlineResponse403
from ..types.inline_response404 import InlineResponse404
from ..types.inline_response409 import InlineResponse409
from ..types.money import Money
from ..types.payment_instruction2 import PaymentInstruction2
from ..types.refund import Refund
from pydantic import ValidationError


OMIT = typing.cast(typing.Any, ...)


class RawCapturesClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._client_wrapper = client_wrapper

    def get(
        self, capture_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[Capture2]:
        """
        Shows details for a captured payment, by ID.

        Parameters
        ----------
        capture_id : str
            The PayPal-generated ID for the captured payment to refund.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[Capture2]
            A successful request returns the HTTP <code>200 OK</code> status code and a JSON response body that shows captured payment details.
        """
        _response = self._client_wrapper.httpx_client.request(
            f"v2/payments/captures/{encode_path_param(capture_id)}",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    Capture2,
                    parse_obj_as(
                        type_=Capture2,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            if _response.status_code == 401:
                raise UnauthorizedError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Any,
                        parse_obj_as(
                            type_=typing.Any,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 403:
                raise ForbiddenError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        InlineResponse403,
                        parse_obj_as(
                            type_=InlineResponse403,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 404:
                raise NotFoundError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        InlineResponse404,
                        parse_obj_as(
                            type_=InlineResponse404,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 500:
                raise InternalServerError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Any,
                        parse_obj_as(
                            type_=typing.Any,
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

    def refund(
        self,
        capture_id: str,
        *,
        pay_pal_request_id: typing.Optional[str] = None,
        pay_pal_auth_assertion: typing.Optional[str] = None,
        amount: typing.Optional[Money] = OMIT,
        custom_id: typing.Optional[str] = OMIT,
        invoice_id: typing.Optional[str] = OMIT,
        note_to_payer: typing.Optional[str] = OMIT,
        payment_instruction: typing.Optional[PaymentInstruction2] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[Refund]:
        """
        Refunds a captured payment, by ID. For a full refund, include an empty payload in the JSON request body. For a partial refund, include an <code>amount</code> object in the JSON request body.

        Parameters
        ----------
        capture_id : str
            The PayPal-generated ID for the captured payment to refund.

        pay_pal_request_id : typing.Optional[str]
            The server stores keys for 45 days.

        pay_pal_auth_assertion : typing.Optional[str]
            An API-caller-provided JSON Web Token (JWT) assertion that identifies the merchant. For details, see [PayPal-Auth-Assertion](/docs/api/reference/api-requests/#paypal-auth-assertion).<blockquote><strong>Note:</strong>For three party transactions in which a partner is managing the API calls on behalf of a merchant, the partner must identify the merchant using either a PayPal-Auth-Assertion header or an access token with target_subject.</blockquote>

        amount : typing.Optional[Money]

        custom_id : typing.Optional[str]
            The API caller-provided external ID. Used to reconcile API caller-initiated transactions with PayPal transactions. Appears in transaction and settlement reports. The pattern is defined by an external party and supports Unicode.

        invoice_id : typing.Optional[str]
            The API caller-provided external invoice ID for this order. The pattern is defined by an external party and supports Unicode.

        note_to_payer : typing.Optional[str]
            The reason for the refund. Appears in both the payer's transaction history and the emails that the payer receives. The pattern is defined by an external party and supports Unicode.

        payment_instruction : typing.Optional[PaymentInstruction2]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[Refund]
            A successful request returns the HTTP <code>201 Created</code> status code and a JSON response body that shows refund details.
        """
        _response = self._client_wrapper.httpx_client.request(
            f"v2/payments/captures/{encode_path_param(capture_id)}/refund",
            method="POST",
            json={
                "amount": convert_and_respect_annotation_metadata(object_=amount, annotation=Money, direction="write"),
                "custom_id": custom_id,
                "invoice_id": invoice_id,
                "note_to_payer": note_to_payer,
                "payment_instruction": convert_and_respect_annotation_metadata(
                    object_=payment_instruction, annotation=PaymentInstruction2, direction="write"
                ),
            },
            headers={
                "content-type": "application/json",
                "PayPal-Request-Id": str(pay_pal_request_id) if pay_pal_request_id is not None else None,
                "Prefer": "return=minimal",
                "PayPal-Auth-Assertion": str(pay_pal_auth_assertion) if pay_pal_auth_assertion is not None else None,
            },
            request_options=request_options,
            omit=OMIT,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    Refund,
                    parse_obj_as(
                        type_=Refund,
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
            if _response.status_code == 401:
                raise UnauthorizedError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Any,
                        parse_obj_as(
                            type_=typing.Any,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 403:
                raise ForbiddenError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        InlineResponse403,
                        parse_obj_as(
                            type_=InlineResponse403,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 404:
                raise NotFoundError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        InlineResponse404,
                        parse_obj_as(
                            type_=InlineResponse404,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 409:
                raise ConflictError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        InlineResponse409,
                        parse_obj_as(
                            type_=InlineResponse409,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 422:
                raise UnprocessableEntityError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Any,
                        parse_obj_as(
                            type_=typing.Any,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 500:
                raise InternalServerError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Any,
                        parse_obj_as(
                            type_=typing.Any,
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


class AsyncRawCapturesClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._client_wrapper = client_wrapper

    async def get(
        self, capture_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[Capture2]:
        """
        Shows details for a captured payment, by ID.

        Parameters
        ----------
        capture_id : str
            The PayPal-generated ID for the captured payment to refund.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[Capture2]
            A successful request returns the HTTP <code>200 OK</code> status code and a JSON response body that shows captured payment details.
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"v2/payments/captures/{encode_path_param(capture_id)}",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    Capture2,
                    parse_obj_as(
                        type_=Capture2,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            if _response.status_code == 401:
                raise UnauthorizedError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Any,
                        parse_obj_as(
                            type_=typing.Any,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 403:
                raise ForbiddenError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        InlineResponse403,
                        parse_obj_as(
                            type_=InlineResponse403,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 404:
                raise NotFoundError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        InlineResponse404,
                        parse_obj_as(
                            type_=InlineResponse404,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 500:
                raise InternalServerError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Any,
                        parse_obj_as(
                            type_=typing.Any,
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

    async def refund(
        self,
        capture_id: str,
        *,
        pay_pal_request_id: typing.Optional[str] = None,
        pay_pal_auth_assertion: typing.Optional[str] = None,
        amount: typing.Optional[Money] = OMIT,
        custom_id: typing.Optional[str] = OMIT,
        invoice_id: typing.Optional[str] = OMIT,
        note_to_payer: typing.Optional[str] = OMIT,
        payment_instruction: typing.Optional[PaymentInstruction2] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[Refund]:
        """
        Refunds a captured payment, by ID. For a full refund, include an empty payload in the JSON request body. For a partial refund, include an <code>amount</code> object in the JSON request body.

        Parameters
        ----------
        capture_id : str
            The PayPal-generated ID for the captured payment to refund.

        pay_pal_request_id : typing.Optional[str]
            The server stores keys for 45 days.

        pay_pal_auth_assertion : typing.Optional[str]
            An API-caller-provided JSON Web Token (JWT) assertion that identifies the merchant. For details, see [PayPal-Auth-Assertion](/docs/api/reference/api-requests/#paypal-auth-assertion).<blockquote><strong>Note:</strong>For three party transactions in which a partner is managing the API calls on behalf of a merchant, the partner must identify the merchant using either a PayPal-Auth-Assertion header or an access token with target_subject.</blockquote>

        amount : typing.Optional[Money]

        custom_id : typing.Optional[str]
            The API caller-provided external ID. Used to reconcile API caller-initiated transactions with PayPal transactions. Appears in transaction and settlement reports. The pattern is defined by an external party and supports Unicode.

        invoice_id : typing.Optional[str]
            The API caller-provided external invoice ID for this order. The pattern is defined by an external party and supports Unicode.

        note_to_payer : typing.Optional[str]
            The reason for the refund. Appears in both the payer's transaction history and the emails that the payer receives. The pattern is defined by an external party and supports Unicode.

        payment_instruction : typing.Optional[PaymentInstruction2]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[Refund]
            A successful request returns the HTTP <code>201 Created</code> status code and a JSON response body that shows refund details.
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"v2/payments/captures/{encode_path_param(capture_id)}/refund",
            method="POST",
            json={
                "amount": convert_and_respect_annotation_metadata(object_=amount, annotation=Money, direction="write"),
                "custom_id": custom_id,
                "invoice_id": invoice_id,
                "note_to_payer": note_to_payer,
                "payment_instruction": convert_and_respect_annotation_metadata(
                    object_=payment_instruction, annotation=PaymentInstruction2, direction="write"
                ),
            },
            headers={
                "content-type": "application/json",
                "PayPal-Request-Id": str(pay_pal_request_id) if pay_pal_request_id is not None else None,
                "Prefer": "return=minimal",
                "PayPal-Auth-Assertion": str(pay_pal_auth_assertion) if pay_pal_auth_assertion is not None else None,
            },
            request_options=request_options,
            omit=OMIT,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    Refund,
                    parse_obj_as(
                        type_=Refund,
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
            if _response.status_code == 401:
                raise UnauthorizedError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Any,
                        parse_obj_as(
                            type_=typing.Any,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 403:
                raise ForbiddenError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        InlineResponse403,
                        parse_obj_as(
                            type_=InlineResponse403,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 404:
                raise NotFoundError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        InlineResponse404,
                        parse_obj_as(
                            type_=InlineResponse404,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 409:
                raise ConflictError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        InlineResponse409,
                        parse_obj_as(
                            type_=InlineResponse409,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 422:
                raise UnprocessableEntityError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Any,
                        parse_obj_as(
                            type_=typing.Any,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 500:
                raise InternalServerError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Any,
                        parse_obj_as(
                            type_=typing.Any,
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
