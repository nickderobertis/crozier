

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
from ..errors.bad_gateway_error import BadGatewayError
from ..errors.bad_request_error import BadRequestError
from ..errors.conflict_error import ConflictError
from ..errors.internal_server_error import InternalServerError
from ..errors.not_found_error import NotFoundError
from ..errors.unauthorized_error import UnauthorizedError
from ..types.error import Error
from ..types.provided_payment import ProvidedPayment
from .types.runtime_archive_subject_request_subject_kind import RuntimeArchiveSubjectRequestSubjectKind
from .types.runtime_archive_subject_response import RuntimeArchiveSubjectResponse
from .types.runtime_create_deal_request_kind import RuntimeCreateDealRequestKind
from .types.runtime_create_deal_request_provider import RuntimeCreateDealRequestProvider
from .types.runtime_create_deal_request_submission import RuntimeCreateDealRequestSubmission
from .types.runtime_create_deal_response import RuntimeCreateDealResponse
from .types.runtime_find_invocation_response import RuntimeFindInvocationResponse
from .types.runtime_get_deal_response import RuntimeGetDealResponse
from pydantic import ValidationError


OMIT = typing.cast(typing.Any, ...)


class RawDealsRuntimeClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._client_wrapper = client_wrapper

    def runtime_find_invocation(
        self,
        *,
        idempotency_key: str,
        service_id: str,
        input_hash: str,
        provider_id: typing.Optional[str] = None,
        provider_url: typing.Optional[str] = None,
        max_price_sats: typing.Optional[int] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[RuntimeFindInvocationResponse]:
        """
        Reads the authenticated requester's local ledger without contacting the provider, creating work, consuming an invitation or initiating payment. Requires the original service, canonical JSON input hash, and at least one provider reference; supplied references must all match. A completed result can be recovered after unpublish or provider shutdown. Pending records remain pending; use the deal-status route to refresh them.

        Parameters
        ----------
        idempotency_key : str

        service_id : str

        input_hash : str

        provider_id : typing.Optional[str]

        provider_url : typing.Optional[str]

        max_price_sats : typing.Optional[int]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[RuntimeFindInvocationResponse]
            Saved invocation; payment_intent is null and no new work is admitted.
        """
        _response = self._client_wrapper.httpx_client.request(
            "v1/runtime/deals",
            method="GET",
            params={
                "idempotency_key": idempotency_key,
                "service_id": service_id,
                "input_hash": input_hash,
                "provider_id": provider_id,
                "provider_url": provider_url,
                "max_price_sats": max_price_sats,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    RuntimeFindInvocationResponse,
                    parse_obj_as(
                        type_=RuntimeFindInvocationResponse,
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
            if _response.status_code == 404:
                raise NotFoundError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Any,
                        parse_obj_as(
                            type_=typing.Any,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 409:
                raise ConflictError(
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

    def runtime_create_deal(
        self,
        *,
        provider: RuntimeCreateDealRequestProvider,
        offer_id: str,
        runtime_create_deal_request_kind: RuntimeCreateDealRequestKind,
        max_price_sats: typing.Optional[int] = OMIT,
        idempotency_key: typing.Optional[str] = OMIT,
        payment: typing.Optional[ProvidedPayment] = OMIT,
        execution: typing.Optional[typing.Dict[str, typing.Any]] = OMIT,
        runtime_create_deal_request_submission: typing.Optional[RuntimeCreateDealRequestSubmission] = OMIT,
        kinds: typing.Optional[typing.Sequence[str]] = OMIT,
        limit: typing.Optional[int] = OMIT,
        confidential_session_hash: typing.Optional[str] = OMIT,
        service_id: typing.Optional[str] = OMIT,
        request_envelope: typing.Optional[typing.Dict[str, typing.Any]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[RuntimeCreateDealResponse]:
        """
        Orchestrates the full quote-and-deal flow against a remote provider: fetches the descriptor, obtains a quote, builds and signs the deal artifact, and submits it to the provider. Returns the signed quote and the resulting `RequesterDealRecord`. If Lightning settlement is required, a `payment_intent` is included with the invoices to pay.

        Parameters
        ----------
        provider : RuntimeCreateDealRequestProvider
            Provider reference. Supply at least one of `provider_id` or `provider_url`.

        offer_id : str
            The offer to use (e.g. `service.echo`).

        runtime_create_deal_request_kind : RuntimeCreateDealRequestKind

        max_price_sats : typing.Optional[int]
            Optional price ceiling in satoshis. The deal is aborted if the provider's quote exceeds this amount.

        idempotency_key : typing.Optional[str]
            Optional idempotency key (max 128 bytes).

        payment : typing.Optional[ProvidedPayment]

        execution : typing.Optional[typing.Dict[str, typing.Any]]
            Describes a Python, container, WASM, or builtin execution. The full `ExecutionWorkload` struct fields depend on runtime.

        runtime_create_deal_request_submission : typing.Optional[RuntimeCreateDealRequestSubmission]
            OCI image reference for a WASM module.

        kinds : typing.Optional[typing.Sequence[str]]
            Event kind strings to query.

        limit : typing.Optional[int]
            Maximum number of events to return.

        confidential_session_hash : typing.Optional[str]

        service_id : typing.Optional[str]

        request_envelope : typing.Optional[typing.Dict[str, typing.Any]]
            Encrypted request envelope for the confidential session.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[RuntimeCreateDealResponse]
            Deal created. Includes quote, deal record, and optional payment intent.
        """
        _response = self._client_wrapper.httpx_client.request(
            "v1/runtime/deals",
            method="POST",
            json={
                "provider": convert_and_respect_annotation_metadata(
                    object_=provider, annotation=RuntimeCreateDealRequestProvider, direction="write"
                ),
                "offer_id": offer_id,
                "max_price_sats": max_price_sats,
                "idempotency_key": idempotency_key,
                "payment": convert_and_respect_annotation_metadata(
                    object_=payment, annotation=ProvidedPayment, direction="write"
                ),
                "kind": runtime_create_deal_request_kind,
                "execution": execution,
                "submission": convert_and_respect_annotation_metadata(
                    object_=runtime_create_deal_request_submission,
                    annotation=RuntimeCreateDealRequestSubmission,
                    direction="write",
                ),
                "kinds": kinds,
                "limit": limit,
                "confidential_session_hash": confidential_session_hash,
                "service_id": service_id,
                "request_envelope": request_envelope,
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
                    RuntimeCreateDealResponse,
                    parse_obj_as(
                        type_=RuntimeCreateDealResponse,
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
            if _response.status_code == 502:
                raise BadGatewayError(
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

    def runtime_get_deal(
        self, deal_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[RuntimeGetDealResponse]:
        """
        Fetches the latest state of an outbound deal by syncing with the remote provider. Verifies the provider's receipt signature before updating the local state. Returns the `RequesterDealRecord`.

        Parameters
        ----------
        deal_id : str
            Deal identifier (artifact hash of the requester-signed deal).

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[RuntimeGetDealResponse]
            Requester deal record.
        """
        _response = self._client_wrapper.httpx_client.request(
            f"v1/runtime/deals/{encode_path_param(deal_id)}",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    RuntimeGetDealResponse,
                    parse_obj_as(
                        type_=RuntimeGetDealResponse,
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
            if _response.status_code == 404:
                raise NotFoundError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Any,
                        parse_obj_as(
                            type_=typing.Any,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 502:
                raise BadGatewayError(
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

    def runtime_archive_subject(
        self,
        subject_kind: RuntimeArchiveSubjectRequestSubjectKind,
        subject_id: str,
        *,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[RuntimeArchiveSubjectResponse]:
        """
        Exports a full cryptographic archive for a deal or job, including all signed artifacts, feed entries, execution evidence records, and Lightning invoice bundles. Useful for auditing and dispute resolution.

        Parameters
        ----------
        subject_kind : RuntimeArchiveSubjectRequestSubjectKind
            Archive subject type. One of `deal`, `job`.

        subject_id : str
            The deal ID or job ID to archive.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[RuntimeArchiveSubjectResponse]
            Archive export.
        """
        _response = self._client_wrapper.httpx_client.request(
            f"v1/runtime/archive/{encode_path_param(subject_kind)}/{encode_path_param(subject_id)}",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    RuntimeArchiveSubjectResponse,
                    parse_obj_as(
                        type_=RuntimeArchiveSubjectResponse,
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
            if _response.status_code == 404:
                raise NotFoundError(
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


class AsyncRawDealsRuntimeClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._client_wrapper = client_wrapper

    async def runtime_find_invocation(
        self,
        *,
        idempotency_key: str,
        service_id: str,
        input_hash: str,
        provider_id: typing.Optional[str] = None,
        provider_url: typing.Optional[str] = None,
        max_price_sats: typing.Optional[int] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[RuntimeFindInvocationResponse]:
        """
        Reads the authenticated requester's local ledger without contacting the provider, creating work, consuming an invitation or initiating payment. Requires the original service, canonical JSON input hash, and at least one provider reference; supplied references must all match. A completed result can be recovered after unpublish or provider shutdown. Pending records remain pending; use the deal-status route to refresh them.

        Parameters
        ----------
        idempotency_key : str

        service_id : str

        input_hash : str

        provider_id : typing.Optional[str]

        provider_url : typing.Optional[str]

        max_price_sats : typing.Optional[int]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[RuntimeFindInvocationResponse]
            Saved invocation; payment_intent is null and no new work is admitted.
        """
        _response = await self._client_wrapper.httpx_client.request(
            "v1/runtime/deals",
            method="GET",
            params={
                "idempotency_key": idempotency_key,
                "service_id": service_id,
                "input_hash": input_hash,
                "provider_id": provider_id,
                "provider_url": provider_url,
                "max_price_sats": max_price_sats,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    RuntimeFindInvocationResponse,
                    parse_obj_as(
                        type_=RuntimeFindInvocationResponse,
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
            if _response.status_code == 404:
                raise NotFoundError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Any,
                        parse_obj_as(
                            type_=typing.Any,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 409:
                raise ConflictError(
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

    async def runtime_create_deal(
        self,
        *,
        provider: RuntimeCreateDealRequestProvider,
        offer_id: str,
        runtime_create_deal_request_kind: RuntimeCreateDealRequestKind,
        max_price_sats: typing.Optional[int] = OMIT,
        idempotency_key: typing.Optional[str] = OMIT,
        payment: typing.Optional[ProvidedPayment] = OMIT,
        execution: typing.Optional[typing.Dict[str, typing.Any]] = OMIT,
        runtime_create_deal_request_submission: typing.Optional[RuntimeCreateDealRequestSubmission] = OMIT,
        kinds: typing.Optional[typing.Sequence[str]] = OMIT,
        limit: typing.Optional[int] = OMIT,
        confidential_session_hash: typing.Optional[str] = OMIT,
        service_id: typing.Optional[str] = OMIT,
        request_envelope: typing.Optional[typing.Dict[str, typing.Any]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[RuntimeCreateDealResponse]:
        """
        Orchestrates the full quote-and-deal flow against a remote provider: fetches the descriptor, obtains a quote, builds and signs the deal artifact, and submits it to the provider. Returns the signed quote and the resulting `RequesterDealRecord`. If Lightning settlement is required, a `payment_intent` is included with the invoices to pay.

        Parameters
        ----------
        provider : RuntimeCreateDealRequestProvider
            Provider reference. Supply at least one of `provider_id` or `provider_url`.

        offer_id : str
            The offer to use (e.g. `service.echo`).

        runtime_create_deal_request_kind : RuntimeCreateDealRequestKind

        max_price_sats : typing.Optional[int]
            Optional price ceiling in satoshis. The deal is aborted if the provider's quote exceeds this amount.

        idempotency_key : typing.Optional[str]
            Optional idempotency key (max 128 bytes).

        payment : typing.Optional[ProvidedPayment]

        execution : typing.Optional[typing.Dict[str, typing.Any]]
            Describes a Python, container, WASM, or builtin execution. The full `ExecutionWorkload` struct fields depend on runtime.

        runtime_create_deal_request_submission : typing.Optional[RuntimeCreateDealRequestSubmission]
            OCI image reference for a WASM module.

        kinds : typing.Optional[typing.Sequence[str]]
            Event kind strings to query.

        limit : typing.Optional[int]
            Maximum number of events to return.

        confidential_session_hash : typing.Optional[str]

        service_id : typing.Optional[str]

        request_envelope : typing.Optional[typing.Dict[str, typing.Any]]
            Encrypted request envelope for the confidential session.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[RuntimeCreateDealResponse]
            Deal created. Includes quote, deal record, and optional payment intent.
        """
        _response = await self._client_wrapper.httpx_client.request(
            "v1/runtime/deals",
            method="POST",
            json={
                "provider": convert_and_respect_annotation_metadata(
                    object_=provider, annotation=RuntimeCreateDealRequestProvider, direction="write"
                ),
                "offer_id": offer_id,
                "max_price_sats": max_price_sats,
                "idempotency_key": idempotency_key,
                "payment": convert_and_respect_annotation_metadata(
                    object_=payment, annotation=ProvidedPayment, direction="write"
                ),
                "kind": runtime_create_deal_request_kind,
                "execution": execution,
                "submission": convert_and_respect_annotation_metadata(
                    object_=runtime_create_deal_request_submission,
                    annotation=RuntimeCreateDealRequestSubmission,
                    direction="write",
                ),
                "kinds": kinds,
                "limit": limit,
                "confidential_session_hash": confidential_session_hash,
                "service_id": service_id,
                "request_envelope": request_envelope,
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
                    RuntimeCreateDealResponse,
                    parse_obj_as(
                        type_=RuntimeCreateDealResponse,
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
            if _response.status_code == 502:
                raise BadGatewayError(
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

    async def runtime_get_deal(
        self, deal_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[RuntimeGetDealResponse]:
        """
        Fetches the latest state of an outbound deal by syncing with the remote provider. Verifies the provider's receipt signature before updating the local state. Returns the `RequesterDealRecord`.

        Parameters
        ----------
        deal_id : str
            Deal identifier (artifact hash of the requester-signed deal).

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[RuntimeGetDealResponse]
            Requester deal record.
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"v1/runtime/deals/{encode_path_param(deal_id)}",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    RuntimeGetDealResponse,
                    parse_obj_as(
                        type_=RuntimeGetDealResponse,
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
            if _response.status_code == 404:
                raise NotFoundError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Any,
                        parse_obj_as(
                            type_=typing.Any,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 502:
                raise BadGatewayError(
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

    async def runtime_archive_subject(
        self,
        subject_kind: RuntimeArchiveSubjectRequestSubjectKind,
        subject_id: str,
        *,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[RuntimeArchiveSubjectResponse]:
        """
        Exports a full cryptographic archive for a deal or job, including all signed artifacts, feed entries, execution evidence records, and Lightning invoice bundles. Useful for auditing and dispute resolution.

        Parameters
        ----------
        subject_kind : RuntimeArchiveSubjectRequestSubjectKind
            Archive subject type. One of `deal`, `job`.

        subject_id : str
            The deal ID or job ID to archive.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[RuntimeArchiveSubjectResponse]
            Archive export.
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"v1/runtime/archive/{encode_path_param(subject_kind)}/{encode_path_param(subject_id)}",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    RuntimeArchiveSubjectResponse,
                    parse_obj_as(
                        type_=RuntimeArchiveSubjectResponse,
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
            if _response.status_code == 404:
                raise NotFoundError(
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
