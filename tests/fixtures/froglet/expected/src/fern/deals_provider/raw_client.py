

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
from ..errors.internal_server_error import InternalServerError
from ..errors.not_found_error import NotFoundError
from ..types.deal_record import DealRecord
from ..types.provided_payment import ProvidedPayment
from ..types.signed_artifact import SignedArtifact
from .types.create_deal_request_kind import CreateDealRequestKind
from .types.create_deal_request_submission import CreateDealRequestSubmission
from .types.create_quote_request_kind import CreateQuoteRequestKind
from .types.create_quote_request_submission import CreateQuoteRequestSubmission
from .types.create_quote_response import CreateQuoteResponse
from pydantic import ValidationError


OMIT = typing.cast(typing.Any, ...)


class RawDealsProviderClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._client_wrapper = client_wrapper

    def create_quote(
        self,
        *,
        offer_id: str,
        requester_id: str,
        create_quote_request_kind: CreateQuoteRequestKind,
        max_price_sats: typing.Optional[int] = OMIT,
        execution: typing.Optional[typing.Dict[str, typing.Any]] = OMIT,
        create_quote_request_submission: typing.Optional[CreateQuoteRequestSubmission] = OMIT,
        kinds: typing.Optional[typing.Sequence[str]] = OMIT,
        limit: typing.Optional[int] = OMIT,
        confidential_session_hash: typing.Optional[str] = OMIT,
        service_id: typing.Optional[str] = OMIT,
        request_envelope: typing.Optional[typing.Dict[str, typing.Any]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[CreateQuoteResponse]:
        """
        The requester sends a quote request specifying the offer, their node ID, and the workload. The provider validates the workload, checks resource limits and pricing, and returns a signed `quote` artifact that can be used to open a deal. Quotes expire at the `expires_at` timestamp in the payload.

        Parameters
        ----------
        offer_id : str
            The offer to quote against (e.g. `service.echo`).

        requester_id : str
            The requester's node ID (hex x-only secp256k1 public key).

        create_quote_request_kind : CreateQuoteRequestKind

        max_price_sats : typing.Optional[int]
            Optional ceiling on the total price (base + success fee) in satoshis. The provider will reject the quote if its price exceeds this value.

        execution : typing.Optional[typing.Dict[str, typing.Any]]
            Describes a Python, container, WASM, or builtin execution. The full `ExecutionWorkload` struct fields depend on runtime.

        create_quote_request_submission : typing.Optional[CreateQuoteRequestSubmission]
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
        HttpResponse[CreateQuoteResponse]
            Signed quote artifact.
        """
        _response = self._client_wrapper.httpx_client.request(
            "v1/provider/quotes",
            method="POST",
            json={
                "offer_id": offer_id,
                "requester_id": requester_id,
                "max_price_sats": max_price_sats,
                "kind": create_quote_request_kind,
                "execution": execution,
                "submission": convert_and_respect_annotation_metadata(
                    object_=create_quote_request_submission, annotation=CreateQuoteRequestSubmission, direction="write"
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
                    CreateQuoteResponse,
                    parse_obj_as(
                        type_=CreateQuoteResponse,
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

    def create_deal(
        self,
        *,
        quote: SignedArtifact,
        deal: SignedArtifact,
        create_deal_request_kind: CreateDealRequestKind,
        idempotency_key: typing.Optional[str] = OMIT,
        payment: typing.Optional[ProvidedPayment] = OMIT,
        execution: typing.Optional[typing.Dict[str, typing.Any]] = OMIT,
        create_deal_request_submission: typing.Optional[CreateDealRequestSubmission] = OMIT,
        kinds: typing.Optional[typing.Sequence[str]] = OMIT,
        limit: typing.Optional[int] = OMIT,
        confidential_session_hash: typing.Optional[str] = OMIT,
        service_id: typing.Optional[str] = OMIT,
        request_envelope: typing.Optional[typing.Dict[str, typing.Any]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[DealRecord]:
        """
        The requester submits a signed `deal` artifact alongside the previously obtained signed `quote` and the workload spec. The provider verifies both artifacts, checks that the deal payment hash is consistent, and begins execution (or queues a payment step for Lightning settlement). Returns a `DealRecord` with the initial status.

        Parameters
        ----------
        quote : SignedArtifact
            The signed quote artifact obtained from `POST /v1/provider/quotes`.

        deal : SignedArtifact
            The requester-signed deal artifact.

        create_deal_request_kind : CreateDealRequestKind

        idempotency_key : typing.Optional[str]
            Optional idempotency key (max 128 bytes). If a deal with this key already exists for the same requester, the existing deal record is returned instead of creating a new one.

        payment : typing.Optional[ProvidedPayment]

        execution : typing.Optional[typing.Dict[str, typing.Any]]
            Describes a Python, container, WASM, or builtin execution. The full `ExecutionWorkload` struct fields depend on runtime.

        create_deal_request_submission : typing.Optional[CreateDealRequestSubmission]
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
        HttpResponse[DealRecord]
            Deal record (may be new or idempotently returned).
        """
        _response = self._client_wrapper.httpx_client.request(
            "v1/provider/deals",
            method="POST",
            json={
                "quote": convert_and_respect_annotation_metadata(
                    object_=quote, annotation=SignedArtifact, direction="write"
                ),
                "deal": convert_and_respect_annotation_metadata(
                    object_=deal, annotation=SignedArtifact, direction="write"
                ),
                "idempotency_key": idempotency_key,
                "payment": convert_and_respect_annotation_metadata(
                    object_=payment, annotation=ProvidedPayment, direction="write"
                ),
                "kind": create_deal_request_kind,
                "execution": execution,
                "submission": convert_and_respect_annotation_metadata(
                    object_=create_deal_request_submission, annotation=CreateDealRequestSubmission, direction="write"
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
                    DealRecord,
                    parse_obj_as(
                        type_=DealRecord,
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

    def get_deal_status(
        self, deal_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[DealRecord]:
        """
        Returns the current `DealRecord` for a deal submitted to this provider. Poll this endpoint to observe status transitions. When `status` is `result_ready` or `succeeded` the `result` and `receipt` fields are populated.

        Parameters
        ----------
        deal_id : str
            The deal identifier (artifact hash of the `deal` artifact).

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[DealRecord]
            Deal record.
        """
        _response = self._client_wrapper.httpx_client.request(
            f"v1/provider/deals/{encode_path_param(deal_id)}",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    DealRecord,
                    parse_obj_as(
                        type_=DealRecord,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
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


class AsyncRawDealsProviderClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._client_wrapper = client_wrapper

    async def create_quote(
        self,
        *,
        offer_id: str,
        requester_id: str,
        create_quote_request_kind: CreateQuoteRequestKind,
        max_price_sats: typing.Optional[int] = OMIT,
        execution: typing.Optional[typing.Dict[str, typing.Any]] = OMIT,
        create_quote_request_submission: typing.Optional[CreateQuoteRequestSubmission] = OMIT,
        kinds: typing.Optional[typing.Sequence[str]] = OMIT,
        limit: typing.Optional[int] = OMIT,
        confidential_session_hash: typing.Optional[str] = OMIT,
        service_id: typing.Optional[str] = OMIT,
        request_envelope: typing.Optional[typing.Dict[str, typing.Any]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[CreateQuoteResponse]:
        """
        The requester sends a quote request specifying the offer, their node ID, and the workload. The provider validates the workload, checks resource limits and pricing, and returns a signed `quote` artifact that can be used to open a deal. Quotes expire at the `expires_at` timestamp in the payload.

        Parameters
        ----------
        offer_id : str
            The offer to quote against (e.g. `service.echo`).

        requester_id : str
            The requester's node ID (hex x-only secp256k1 public key).

        create_quote_request_kind : CreateQuoteRequestKind

        max_price_sats : typing.Optional[int]
            Optional ceiling on the total price (base + success fee) in satoshis. The provider will reject the quote if its price exceeds this value.

        execution : typing.Optional[typing.Dict[str, typing.Any]]
            Describes a Python, container, WASM, or builtin execution. The full `ExecutionWorkload` struct fields depend on runtime.

        create_quote_request_submission : typing.Optional[CreateQuoteRequestSubmission]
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
        AsyncHttpResponse[CreateQuoteResponse]
            Signed quote artifact.
        """
        _response = await self._client_wrapper.httpx_client.request(
            "v1/provider/quotes",
            method="POST",
            json={
                "offer_id": offer_id,
                "requester_id": requester_id,
                "max_price_sats": max_price_sats,
                "kind": create_quote_request_kind,
                "execution": execution,
                "submission": convert_and_respect_annotation_metadata(
                    object_=create_quote_request_submission, annotation=CreateQuoteRequestSubmission, direction="write"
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
                    CreateQuoteResponse,
                    parse_obj_as(
                        type_=CreateQuoteResponse,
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

    async def create_deal(
        self,
        *,
        quote: SignedArtifact,
        deal: SignedArtifact,
        create_deal_request_kind: CreateDealRequestKind,
        idempotency_key: typing.Optional[str] = OMIT,
        payment: typing.Optional[ProvidedPayment] = OMIT,
        execution: typing.Optional[typing.Dict[str, typing.Any]] = OMIT,
        create_deal_request_submission: typing.Optional[CreateDealRequestSubmission] = OMIT,
        kinds: typing.Optional[typing.Sequence[str]] = OMIT,
        limit: typing.Optional[int] = OMIT,
        confidential_session_hash: typing.Optional[str] = OMIT,
        service_id: typing.Optional[str] = OMIT,
        request_envelope: typing.Optional[typing.Dict[str, typing.Any]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[DealRecord]:
        """
        The requester submits a signed `deal` artifact alongside the previously obtained signed `quote` and the workload spec. The provider verifies both artifacts, checks that the deal payment hash is consistent, and begins execution (or queues a payment step for Lightning settlement). Returns a `DealRecord` with the initial status.

        Parameters
        ----------
        quote : SignedArtifact
            The signed quote artifact obtained from `POST /v1/provider/quotes`.

        deal : SignedArtifact
            The requester-signed deal artifact.

        create_deal_request_kind : CreateDealRequestKind

        idempotency_key : typing.Optional[str]
            Optional idempotency key (max 128 bytes). If a deal with this key already exists for the same requester, the existing deal record is returned instead of creating a new one.

        payment : typing.Optional[ProvidedPayment]

        execution : typing.Optional[typing.Dict[str, typing.Any]]
            Describes a Python, container, WASM, or builtin execution. The full `ExecutionWorkload` struct fields depend on runtime.

        create_deal_request_submission : typing.Optional[CreateDealRequestSubmission]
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
        AsyncHttpResponse[DealRecord]
            Deal record (may be new or idempotently returned).
        """
        _response = await self._client_wrapper.httpx_client.request(
            "v1/provider/deals",
            method="POST",
            json={
                "quote": convert_and_respect_annotation_metadata(
                    object_=quote, annotation=SignedArtifact, direction="write"
                ),
                "deal": convert_and_respect_annotation_metadata(
                    object_=deal, annotation=SignedArtifact, direction="write"
                ),
                "idempotency_key": idempotency_key,
                "payment": convert_and_respect_annotation_metadata(
                    object_=payment, annotation=ProvidedPayment, direction="write"
                ),
                "kind": create_deal_request_kind,
                "execution": execution,
                "submission": convert_and_respect_annotation_metadata(
                    object_=create_deal_request_submission, annotation=CreateDealRequestSubmission, direction="write"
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
                    DealRecord,
                    parse_obj_as(
                        type_=DealRecord,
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

    async def get_deal_status(
        self, deal_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[DealRecord]:
        """
        Returns the current `DealRecord` for a deal submitted to this provider. Poll this endpoint to observe status transitions. When `status` is `result_ready` or `succeeded` the `result` and `receipt` fields are populated.

        Parameters
        ----------
        deal_id : str
            The deal identifier (artifact hash of the `deal` artifact).

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[DealRecord]
            Deal record.
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"v1/provider/deals/{encode_path_param(deal_id)}",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    DealRecord,
                    parse_obj_as(
                        type_=DealRecord,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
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
