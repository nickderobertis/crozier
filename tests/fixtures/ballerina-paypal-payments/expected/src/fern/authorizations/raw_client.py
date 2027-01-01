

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
from ..types.authorization2 import Authorization2
from ..types.capture2 import Capture2
from ..types.inline_response403 import InlineResponse403
from ..types.inline_response404 import InlineResponse404
from ..types.inline_response409 import InlineResponse409
from ..types.money import Money
from ..types.payment_instruction import PaymentInstruction
from pydantic import ValidationError


OMIT = typing.cast(typing.Any, ...)


class RawAuthorizationsClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._client_wrapper = client_wrapper

    def get(
        self, authorization_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[Authorization2]:
        """
        Shows details for an authorized payment, by ID.

        Parameters
        ----------
        authorization_id : str
            The PayPal-generated ID for the authorized payment to void.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[Authorization2]
            A successful request returns the HTTP <code>200 OK</code> status code and a JSON response body that shows authorization details.
        """
        _response = self._client_wrapper.httpx_client.request(
            f"v2/payments/authorizations/{encode_path_param(authorization_id)}",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    Authorization2,
                    parse_obj_as(
                        type_=Authorization2,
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

    def capture(
        self,
        authorization_id: str,
        *,
        pay_pal_request_id: typing.Optional[str] = None,
        invoice_id: typing.Optional[str] = OMIT,
        note_to_payer: typing.Optional[str] = OMIT,
        amount: typing.Optional[Money] = OMIT,
        final_capture: typing.Optional[bool] = OMIT,
        payment_instruction: typing.Optional[PaymentInstruction] = OMIT,
        soft_descriptor: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[Capture2]:
        """
        Captures an authorized payment, by ID.

        Parameters
        ----------
        authorization_id : str
            The PayPal-generated ID for the authorized payment to void.

        pay_pal_request_id : typing.Optional[str]
            The server stores keys for 45 days.

        invoice_id : typing.Optional[str]
            The API caller-provided external invoice number for this order. Appears in both the payer's transaction history and the emails that the payer receives.

        note_to_payer : typing.Optional[str]
            An informational note about this settlement. Appears in both the payer's transaction history and the emails that the payer receives.

        amount : typing.Optional[Money]

        final_capture : typing.Optional[bool]
            Indicates whether you can make additional captures against the authorized payment. Set to `true` if you do not intend to capture additional payments against the authorization. Set to `false` if you intend to capture additional payments against the authorization.

        payment_instruction : typing.Optional[PaymentInstruction]

        soft_descriptor : typing.Optional[str]
            The payment descriptor on the payer's account statement.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[Capture2]
            A successful request returns the HTTP <code>201 Created</code> status code and a JSON response body that shows captured payment details.
        """
        _response = self._client_wrapper.httpx_client.request(
            f"v2/payments/authorizations/{encode_path_param(authorization_id)}/capture",
            method="POST",
            json={
                "invoice_id": invoice_id,
                "note_to_payer": note_to_payer,
                "amount": convert_and_respect_annotation_metadata(object_=amount, annotation=Money, direction="write"),
                "final_capture": final_capture,
                "payment_instruction": convert_and_respect_annotation_metadata(
                    object_=payment_instruction, annotation=PaymentInstruction, direction="write"
                ),
                "soft_descriptor": soft_descriptor,
            },
            headers={
                "content-type": "application/json",
                "PayPal-Request-Id": str(pay_pal_request_id) if pay_pal_request_id is not None else None,
                "Prefer": "return=minimal",
            },
            request_options=request_options,
            omit=OMIT,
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

    def reauthorize(
        self,
        authorization_id: str,
        *,
        pay_pal_request_id: typing.Optional[str] = None,
        amount: typing.Optional[Money] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[Authorization2]:
        """
        Reauthorizes an authorized PayPal account payment, by ID. To ensure that funds are still available, reauthorize a payment after its initial three-day honor period expires. Within the 29-day authorization period, you can issue multiple re-authorizations after the honor period expires.<br/><br/>If 30 days have transpired since the date of the original authorization, you must create an authorized payment instead of reauthorizing the original authorized payment.<br/><br/>A reauthorized payment itself has a new honor period of three days.<br/><br/>You can reauthorize an authorized payment from 4 to 29 days after the 3-day honor period. The allowed amount depends on context and geography, for example in US it is up to 115% of the original authorized amount, not to exceed an increase of $75 USD.<br/><br/>Supports only the `amount` request parameter.<blockquote><strong>Note:</strong> This request is currently not supported for Partner use cases.</blockquote>

        Parameters
        ----------
        authorization_id : str
            The PayPal-generated ID for the authorized payment to void.

        pay_pal_request_id : typing.Optional[str]
            The server stores keys for 45 days.

        amount : typing.Optional[Money]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[Authorization2]
            A successful request returns the HTTP <code>201 Created</code> status code and a JSON response body that shows the reauthorized payment details.
        """
        _response = self._client_wrapper.httpx_client.request(
            f"v2/payments/authorizations/{encode_path_param(authorization_id)}/reauthorize",
            method="POST",
            json={
                "amount": convert_and_respect_annotation_metadata(object_=amount, annotation=Money, direction="write"),
            },
            headers={
                "content-type": "application/json",
                "PayPal-Request-Id": str(pay_pal_request_id) if pay_pal_request_id is not None else None,
                "Prefer": "return=minimal",
            },
            request_options=request_options,
            omit=OMIT,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    Authorization2,
                    parse_obj_as(
                        type_=Authorization2,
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

    def void(
        self,
        authorization_id: str,
        *,
        pay_pal_auth_assertion: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[typing.Optional[Authorization2]]:
        """
        Voids, or cancels, an authorized payment, by ID. You cannot void an authorized payment that has been fully captured.

        Parameters
        ----------
        authorization_id : str
            The PayPal-generated ID for the authorized payment to void.

        pay_pal_auth_assertion : typing.Optional[str]
            An API-caller-provided JSON Web Token (JWT) assertion that identifies the merchant. For details, see [PayPal-Auth-Assertion](/docs/api/reference/api-requests/#paypal-auth-assertion).<blockquote><strong>Note:</strong>For three party transactions in which a partner is managing the API calls on behalf of a merchant, the partner must identify the merchant using either a PayPal-Auth-Assertion header or an access token with target_subject.</blockquote>

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[typing.Optional[Authorization2]]
            A successful request returns the HTTP <code>200 OK</code> status code and a JSON response body that shows authorization details. This response is returned when the Prefer header is set to return=representation.
        """
        _response = self._client_wrapper.httpx_client.request(
            f"v2/payments/authorizations/{encode_path_param(authorization_id)}/void",
            method="POST",
            headers={
                "PayPal-Auth-Assertion": str(pay_pal_auth_assertion) if pay_pal_auth_assertion is not None else None,
                "Prefer": "return=minimal",
            },
            request_options=request_options,
        )
        try:
            if _response is None or not _response.text.strip():
                return HttpResponse(response=_response, data=None)
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    typing.Optional[Authorization2],
                    parse_obj_as(
                        type_=typing.Optional[Authorization2],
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


class AsyncRawAuthorizationsClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._client_wrapper = client_wrapper

    async def get(
        self, authorization_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[Authorization2]:
        """
        Shows details for an authorized payment, by ID.

        Parameters
        ----------
        authorization_id : str
            The PayPal-generated ID for the authorized payment to void.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[Authorization2]
            A successful request returns the HTTP <code>200 OK</code> status code and a JSON response body that shows authorization details.
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"v2/payments/authorizations/{encode_path_param(authorization_id)}",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    Authorization2,
                    parse_obj_as(
                        type_=Authorization2,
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

    async def capture(
        self,
        authorization_id: str,
        *,
        pay_pal_request_id: typing.Optional[str] = None,
        invoice_id: typing.Optional[str] = OMIT,
        note_to_payer: typing.Optional[str] = OMIT,
        amount: typing.Optional[Money] = OMIT,
        final_capture: typing.Optional[bool] = OMIT,
        payment_instruction: typing.Optional[PaymentInstruction] = OMIT,
        soft_descriptor: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[Capture2]:
        """
        Captures an authorized payment, by ID.

        Parameters
        ----------
        authorization_id : str
            The PayPal-generated ID for the authorized payment to void.

        pay_pal_request_id : typing.Optional[str]
            The server stores keys for 45 days.

        invoice_id : typing.Optional[str]
            The API caller-provided external invoice number for this order. Appears in both the payer's transaction history and the emails that the payer receives.

        note_to_payer : typing.Optional[str]
            An informational note about this settlement. Appears in both the payer's transaction history and the emails that the payer receives.

        amount : typing.Optional[Money]

        final_capture : typing.Optional[bool]
            Indicates whether you can make additional captures against the authorized payment. Set to `true` if you do not intend to capture additional payments against the authorization. Set to `false` if you intend to capture additional payments against the authorization.

        payment_instruction : typing.Optional[PaymentInstruction]

        soft_descriptor : typing.Optional[str]
            The payment descriptor on the payer's account statement.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[Capture2]
            A successful request returns the HTTP <code>201 Created</code> status code and a JSON response body that shows captured payment details.
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"v2/payments/authorizations/{encode_path_param(authorization_id)}/capture",
            method="POST",
            json={
                "invoice_id": invoice_id,
                "note_to_payer": note_to_payer,
                "amount": convert_and_respect_annotation_metadata(object_=amount, annotation=Money, direction="write"),
                "final_capture": final_capture,
                "payment_instruction": convert_and_respect_annotation_metadata(
                    object_=payment_instruction, annotation=PaymentInstruction, direction="write"
                ),
                "soft_descriptor": soft_descriptor,
            },
            headers={
                "content-type": "application/json",
                "PayPal-Request-Id": str(pay_pal_request_id) if pay_pal_request_id is not None else None,
                "Prefer": "return=minimal",
            },
            request_options=request_options,
            omit=OMIT,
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

    async def reauthorize(
        self,
        authorization_id: str,
        *,
        pay_pal_request_id: typing.Optional[str] = None,
        amount: typing.Optional[Money] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[Authorization2]:
        """
        Reauthorizes an authorized PayPal account payment, by ID. To ensure that funds are still available, reauthorize a payment after its initial three-day honor period expires. Within the 29-day authorization period, you can issue multiple re-authorizations after the honor period expires.<br/><br/>If 30 days have transpired since the date of the original authorization, you must create an authorized payment instead of reauthorizing the original authorized payment.<br/><br/>A reauthorized payment itself has a new honor period of three days.<br/><br/>You can reauthorize an authorized payment from 4 to 29 days after the 3-day honor period. The allowed amount depends on context and geography, for example in US it is up to 115% of the original authorized amount, not to exceed an increase of $75 USD.<br/><br/>Supports only the `amount` request parameter.<blockquote><strong>Note:</strong> This request is currently not supported for Partner use cases.</blockquote>

        Parameters
        ----------
        authorization_id : str
            The PayPal-generated ID for the authorized payment to void.

        pay_pal_request_id : typing.Optional[str]
            The server stores keys for 45 days.

        amount : typing.Optional[Money]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[Authorization2]
            A successful request returns the HTTP <code>201 Created</code> status code and a JSON response body that shows the reauthorized payment details.
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"v2/payments/authorizations/{encode_path_param(authorization_id)}/reauthorize",
            method="POST",
            json={
                "amount": convert_and_respect_annotation_metadata(object_=amount, annotation=Money, direction="write"),
            },
            headers={
                "content-type": "application/json",
                "PayPal-Request-Id": str(pay_pal_request_id) if pay_pal_request_id is not None else None,
                "Prefer": "return=minimal",
            },
            request_options=request_options,
            omit=OMIT,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    Authorization2,
                    parse_obj_as(
                        type_=Authorization2,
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

    async def void(
        self,
        authorization_id: str,
        *,
        pay_pal_auth_assertion: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[typing.Optional[Authorization2]]:
        """
        Voids, or cancels, an authorized payment, by ID. You cannot void an authorized payment that has been fully captured.

        Parameters
        ----------
        authorization_id : str
            The PayPal-generated ID for the authorized payment to void.

        pay_pal_auth_assertion : typing.Optional[str]
            An API-caller-provided JSON Web Token (JWT) assertion that identifies the merchant. For details, see [PayPal-Auth-Assertion](/docs/api/reference/api-requests/#paypal-auth-assertion).<blockquote><strong>Note:</strong>For three party transactions in which a partner is managing the API calls on behalf of a merchant, the partner must identify the merchant using either a PayPal-Auth-Assertion header or an access token with target_subject.</blockquote>

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[typing.Optional[Authorization2]]
            A successful request returns the HTTP <code>200 OK</code> status code and a JSON response body that shows authorization details. This response is returned when the Prefer header is set to return=representation.
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"v2/payments/authorizations/{encode_path_param(authorization_id)}/void",
            method="POST",
            headers={
                "PayPal-Auth-Assertion": str(pay_pal_auth_assertion) if pay_pal_auth_assertion is not None else None,
                "Prefer": "return=minimal",
            },
            request_options=request_options,
        )
        try:
            if _response is None or not _response.text.strip():
                return AsyncHttpResponse(response=_response, data=None)
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    typing.Optional[Authorization2],
                    parse_obj_as(
                        type_=typing.Optional[Authorization2],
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
