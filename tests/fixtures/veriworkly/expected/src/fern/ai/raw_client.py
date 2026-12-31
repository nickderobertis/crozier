

import typing
from json.decoder import JSONDecodeError

from ..core.api_error import ApiError
from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.http_response import AsyncHttpResponse, HttpResponse
from ..core.parse_error import ParsingError
from ..core.pydantic_utilities import parse_obj_as
from ..core.request_options import RequestOptions
from ..core.serialization import convert_and_respect_annotation_metadata
from ..errors.bad_gateway_error import BadGatewayError
from ..errors.bad_request_error import BadRequestError
from ..errors.conflict_error import ConflictError
from ..errors.forbidden_error import ForbiddenError
from ..errors.payment_required_error import PaymentRequiredError
from ..errors.service_unavailable_error import ServiceUnavailableError
from ..errors.unauthorized_error import UnauthorizedError
from ..types.ai_action_key import AiActionKey
from ..types.ai_actions_response import AiActionsResponse
from ..types.ai_generate_response import AiGenerateResponse
from ..types.error_response import ErrorResponse
from .types.ai_generate_request_input import AiGenerateRequestInput
from .types.ai_generate_request_mode import AiGenerateRequestMode
from pydantic import ValidationError


OMIT = typing.cast(typing.Any, ...)


class RawAiClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._client_wrapper = client_wrapper

    def get_ai_actions(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[AiActionsResponse]:
        """
        Lists every available AI generation action along with its Standard and Expert mode credit
        costs. Use this to build pricing UI before calling `/ai/generate`.

        Costs only — no user data is returned, and no credits are spent. This endpoint carries no
        scope requirement, but it is not open to the public: the request must carry an API key or
        originate from a whitelisted first-party origin, or it is rejected with `401`.

        The response always contains an entry for all seven action keys. **Treat this endpoint as the
        only source of truth for pricing** — the actual credit values come from server-side
        configuration and can change without a documentation update, so read them at runtime rather
        than hardcoding the illustrative numbers shown here.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[AiActionsResponse]
            Actions fetched successfully
        """
        _response = self._client_wrapper.httpx_client.request(
            "api/v1/ai/actions",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    AiActionsResponse,
                    parse_obj_as(
                        type_=AiActionsResponse,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            if _response.status_code == 401:
                raise UnauthorizedError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ErrorResponse,
                        parse_obj_as(
                            type_=ErrorResponse,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 503:
                raise ServiceUnavailableError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ErrorResponse,
                        parse_obj_as(
                            type_=ErrorResponse,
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

    def generate_ai_content(
        self,
        *,
        action: AiActionKey,
        input: AiGenerateRequestInput,
        request_id: str,
        mode: typing.Optional[AiGenerateRequestMode] = OMIT,
        document_id: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[AiGenerateResponse]:
        """
        Runs an AI generation action (rewriting a section, generating a cover letter, tailoring a
        resume to a job description, etc). Requires the `ai:write` scope when called with an API key.

        Credits are handled with a two-phase reserve → commit/release flow: the cost for the chosen
        action + mode is reserved from the caller's AI credit wallet before the AI provider is called,
        then committed only after a successful response. If the AI call fails or errors out, the
        reservation is released instead of committed — a failed generation never burns credits.

        Expert mode uses a stronger, more expensive model than Standard mode for the same action.

        Parameters
        ----------
        action : AiActionKey

        input : AiGenerateRequestInput
            Required, though every field inside it is optional and defaults to an empty string. At
            least one of `text`, `context`, or `jobDescription` must be non-empty or the request fails
            with `400`. Per-action character limits apply — see `GET /ai/actions`.

        request_id : str
            Client-generated idempotency key. Credits are reserved against this id before generation and only committed on success — a failed or errored generation releases the reservation instead of spending credits.

        mode : typing.Optional[AiGenerateRequestMode]
            Expert mode uses a stronger model at a higher credit cost.

        document_id : typing.Optional[str]
            Optional document to associate the credit transaction with.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[AiGenerateResponse]
            Content generated successfully
        """
        _response = self._client_wrapper.httpx_client.request(
            "api/v1/ai/generate",
            method="POST",
            json={
                "action": action,
                "mode": mode,
                "input": convert_and_respect_annotation_metadata(
                    object_=input, annotation=AiGenerateRequestInput, direction="write"
                ),
                "requestId": request_id,
                "documentId": document_id,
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
                    AiGenerateResponse,
                    parse_obj_as(
                        type_=AiGenerateResponse,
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
                        ErrorResponse,
                        parse_obj_as(
                            type_=ErrorResponse,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 402:
                raise PaymentRequiredError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ErrorResponse,
                        parse_obj_as(
                            type_=ErrorResponse,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 403:
                raise ForbiddenError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ErrorResponse,
                        parse_obj_as(
                            type_=ErrorResponse,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 409:
                raise ConflictError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ErrorResponse,
                        parse_obj_as(
                            type_=ErrorResponse,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 502:
                raise BadGatewayError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ErrorResponse,
                        parse_obj_as(
                            type_=ErrorResponse,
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


class AsyncRawAiClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._client_wrapper = client_wrapper

    async def get_ai_actions(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[AiActionsResponse]:
        """
        Lists every available AI generation action along with its Standard and Expert mode credit
        costs. Use this to build pricing UI before calling `/ai/generate`.

        Costs only — no user data is returned, and no credits are spent. This endpoint carries no
        scope requirement, but it is not open to the public: the request must carry an API key or
        originate from a whitelisted first-party origin, or it is rejected with `401`.

        The response always contains an entry for all seven action keys. **Treat this endpoint as the
        only source of truth for pricing** — the actual credit values come from server-side
        configuration and can change without a documentation update, so read them at runtime rather
        than hardcoding the illustrative numbers shown here.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[AiActionsResponse]
            Actions fetched successfully
        """
        _response = await self._client_wrapper.httpx_client.request(
            "api/v1/ai/actions",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    AiActionsResponse,
                    parse_obj_as(
                        type_=AiActionsResponse,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            if _response.status_code == 401:
                raise UnauthorizedError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ErrorResponse,
                        parse_obj_as(
                            type_=ErrorResponse,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 503:
                raise ServiceUnavailableError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ErrorResponse,
                        parse_obj_as(
                            type_=ErrorResponse,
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

    async def generate_ai_content(
        self,
        *,
        action: AiActionKey,
        input: AiGenerateRequestInput,
        request_id: str,
        mode: typing.Optional[AiGenerateRequestMode] = OMIT,
        document_id: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[AiGenerateResponse]:
        """
        Runs an AI generation action (rewriting a section, generating a cover letter, tailoring a
        resume to a job description, etc). Requires the `ai:write` scope when called with an API key.

        Credits are handled with a two-phase reserve → commit/release flow: the cost for the chosen
        action + mode is reserved from the caller's AI credit wallet before the AI provider is called,
        then committed only after a successful response. If the AI call fails or errors out, the
        reservation is released instead of committed — a failed generation never burns credits.

        Expert mode uses a stronger, more expensive model than Standard mode for the same action.

        Parameters
        ----------
        action : AiActionKey

        input : AiGenerateRequestInput
            Required, though every field inside it is optional and defaults to an empty string. At
            least one of `text`, `context`, or `jobDescription` must be non-empty or the request fails
            with `400`. Per-action character limits apply — see `GET /ai/actions`.

        request_id : str
            Client-generated idempotency key. Credits are reserved against this id before generation and only committed on success — a failed or errored generation releases the reservation instead of spending credits.

        mode : typing.Optional[AiGenerateRequestMode]
            Expert mode uses a stronger model at a higher credit cost.

        document_id : typing.Optional[str]
            Optional document to associate the credit transaction with.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[AiGenerateResponse]
            Content generated successfully
        """
        _response = await self._client_wrapper.httpx_client.request(
            "api/v1/ai/generate",
            method="POST",
            json={
                "action": action,
                "mode": mode,
                "input": convert_and_respect_annotation_metadata(
                    object_=input, annotation=AiGenerateRequestInput, direction="write"
                ),
                "requestId": request_id,
                "documentId": document_id,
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
                    AiGenerateResponse,
                    parse_obj_as(
                        type_=AiGenerateResponse,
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
                        ErrorResponse,
                        parse_obj_as(
                            type_=ErrorResponse,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 402:
                raise PaymentRequiredError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ErrorResponse,
                        parse_obj_as(
                            type_=ErrorResponse,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 403:
                raise ForbiddenError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ErrorResponse,
                        parse_obj_as(
                            type_=ErrorResponse,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 409:
                raise ConflictError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ErrorResponse,
                        parse_obj_as(
                            type_=ErrorResponse,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 502:
                raise BadGatewayError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ErrorResponse,
                        parse_obj_as(
                            type_=ErrorResponse,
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
