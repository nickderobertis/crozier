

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
from ..errors.too_many_requests_error import TooManyRequestsError
from ..types.error import Error
from ..types.job_record import JobRecord
from ..types.provided_payment import ProvidedPayment
from .types.create_job_request_kind import CreateJobRequestKind
from .types.execute_wasm_request_submission import ExecuteWasmRequestSubmission
from pydantic import ValidationError


OMIT = typing.cast(typing.Any, ...)


class RawExecutionClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._client_wrapper = client_wrapper

    def execute_wasm(
        self,
        *,
        submission: ExecuteWasmRequestSubmission,
        payment: typing.Optional[ProvidedPayment] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[typing.Dict[str, typing.Any]]:
        """
        Submits an inline WASM module (hex-encoded) with input for immediate execution. Blocks until execution completes or the per-node timeout elapses. Maximum module size is 512 KiB (hex). Maximum input is 128 KiB (hex). Only available on the runtime port and requires runtime bearer authentication.

        Parameters
        ----------
        submission : ExecuteWasmRequestSubmission
            WASM submission details.

        payment : typing.Optional[ProvidedPayment]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[typing.Dict[str, typing.Any]]
            Execution result.
        """
        _response = self._client_wrapper.httpx_client.request(
            "v1/node/execute/wasm",
            method="POST",
            json={
                "submission": convert_and_respect_annotation_metadata(
                    object_=submission, annotation=ExecuteWasmRequestSubmission, direction="write"
                ),
                "payment": convert_and_respect_annotation_metadata(
                    object_=payment, annotation=ProvidedPayment, direction="write"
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
                    typing.Dict[str, typing.Any],
                    parse_obj_as(
                        type_=typing.Dict[str, typing.Any],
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

    def create_job(
        self,
        *,
        kind: CreateJobRequestKind,
        idempotency_key: typing.Optional[str] = OMIT,
        payment: typing.Optional[ProvidedPayment] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[JobRecord]:
        """
        Enqueues an async job. Supported job kinds: `wasm` (inline module), `oci_wasm` (OCI image reference), and `execution` (arbitrary execution workload). The job ID is returned immediately; poll `GET /v1/node/jobs/{job_id}` for status. An optional `idempotency_key` ensures at-most-once creation. Priced async jobs do not currently support token-based settlement: Lightning-priced work must use the signed quote/deal flow, and Stripe/x402 paid work must use synchronous `/v1/node/events/query` or `/v1/node/execute/wasm` until durable async payment reservations are implemented. Requires runtime bearer authentication.

        Parameters
        ----------
        kind : CreateJobRequestKind
            Job variant discriminator.

        idempotency_key : typing.Optional[str]
            Optional idempotency key (max 128 bytes). Repeated requests with the same key return the existing job.

        payment : typing.Optional[ProvidedPayment]
            Reserved for future paid async-job support. Current priced async jobs are rejected before payment reservation.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[JobRecord]
            Created (or idempotently returned) job record.
        """
        _response = self._client_wrapper.httpx_client.request(
            "v1/node/jobs",
            method="POST",
            json={
                "kind": kind,
                "idempotency_key": idempotency_key,
                "payment": convert_and_respect_annotation_metadata(
                    object_=payment, annotation=ProvidedPayment, direction="write"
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
                    JobRecord,
                    parse_obj_as(
                        type_=JobRecord,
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

    def get_job_status(
        self, job_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[JobRecord]:
        """
        Returns the current state of an async job. When `status` is `succeeded`, the `result` field contains the execution output. When `status` is `failed`, the `error` field is populated. Requires runtime bearer authentication.

        Parameters
        ----------
        job_id : str
            Hex job identifier returned by `POST /v1/node/jobs`.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[JobRecord]
            Job record.
        """
        _response = self._client_wrapper.httpx_client.request(
            f"v1/node/jobs/{encode_path_param(job_id)}",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    JobRecord,
                    parse_obj_as(
                        type_=JobRecord,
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


class AsyncRawExecutionClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._client_wrapper = client_wrapper

    async def execute_wasm(
        self,
        *,
        submission: ExecuteWasmRequestSubmission,
        payment: typing.Optional[ProvidedPayment] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[typing.Dict[str, typing.Any]]:
        """
        Submits an inline WASM module (hex-encoded) with input for immediate execution. Blocks until execution completes or the per-node timeout elapses. Maximum module size is 512 KiB (hex). Maximum input is 128 KiB (hex). Only available on the runtime port and requires runtime bearer authentication.

        Parameters
        ----------
        submission : ExecuteWasmRequestSubmission
            WASM submission details.

        payment : typing.Optional[ProvidedPayment]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[typing.Dict[str, typing.Any]]
            Execution result.
        """
        _response = await self._client_wrapper.httpx_client.request(
            "v1/node/execute/wasm",
            method="POST",
            json={
                "submission": convert_and_respect_annotation_metadata(
                    object_=submission, annotation=ExecuteWasmRequestSubmission, direction="write"
                ),
                "payment": convert_and_respect_annotation_metadata(
                    object_=payment, annotation=ProvidedPayment, direction="write"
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
                    typing.Dict[str, typing.Any],
                    parse_obj_as(
                        type_=typing.Dict[str, typing.Any],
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

    async def create_job(
        self,
        *,
        kind: CreateJobRequestKind,
        idempotency_key: typing.Optional[str] = OMIT,
        payment: typing.Optional[ProvidedPayment] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[JobRecord]:
        """
        Enqueues an async job. Supported job kinds: `wasm` (inline module), `oci_wasm` (OCI image reference), and `execution` (arbitrary execution workload). The job ID is returned immediately; poll `GET /v1/node/jobs/{job_id}` for status. An optional `idempotency_key` ensures at-most-once creation. Priced async jobs do not currently support token-based settlement: Lightning-priced work must use the signed quote/deal flow, and Stripe/x402 paid work must use synchronous `/v1/node/events/query` or `/v1/node/execute/wasm` until durable async payment reservations are implemented. Requires runtime bearer authentication.

        Parameters
        ----------
        kind : CreateJobRequestKind
            Job variant discriminator.

        idempotency_key : typing.Optional[str]
            Optional idempotency key (max 128 bytes). Repeated requests with the same key return the existing job.

        payment : typing.Optional[ProvidedPayment]
            Reserved for future paid async-job support. Current priced async jobs are rejected before payment reservation.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[JobRecord]
            Created (or idempotently returned) job record.
        """
        _response = await self._client_wrapper.httpx_client.request(
            "v1/node/jobs",
            method="POST",
            json={
                "kind": kind,
                "idempotency_key": idempotency_key,
                "payment": convert_and_respect_annotation_metadata(
                    object_=payment, annotation=ProvidedPayment, direction="write"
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
                    JobRecord,
                    parse_obj_as(
                        type_=JobRecord,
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

    async def get_job_status(
        self, job_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[JobRecord]:
        """
        Returns the current state of an async job. When `status` is `succeeded`, the `result` field contains the execution output. When `status` is `failed`, the `error` field is populated. Requires runtime bearer authentication.

        Parameters
        ----------
        job_id : str
            Hex job identifier returned by `POST /v1/node/jobs`.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[JobRecord]
            Job record.
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"v1/node/jobs/{encode_path_param(job_id)}",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    JobRecord,
                    parse_obj_as(
                        type_=JobRecord,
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
