

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.job_record import JobRecord
from ..types.provided_payment import ProvidedPayment
from .raw_client import AsyncRawExecutionClient, RawExecutionClient
from .types.create_job_request_kind import CreateJobRequestKind
from .types.execute_wasm_request_submission import ExecuteWasmRequestSubmission


OMIT = typing.cast(typing.Any, ...)


class ExecutionClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawExecutionClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawExecutionClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawExecutionClient
        """
        return self._raw_client

    def execute_wasm(
        self,
        *,
        submission: ExecuteWasmRequestSubmission,
        payment: typing.Optional[ProvidedPayment] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> typing.Dict[str, typing.Any]:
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
        typing.Dict[str, typing.Any]
            Execution result.

        Examples
        --------
        from fern.execution import ExecuteWasmRequestSubmission

        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.execution.execute_wasm(
            submission=ExecuteWasmRequestSubmission(
                schema_version="schema_version",
                submission_type="submission_type",
                workload={"key": "value"},
                module_bytes_hex="module_bytes_hex",
            ),
        )
        """
        _response = self._raw_client.execute_wasm(
            submission=submission, payment=payment, request_options=request_options
        )
        return _response.data

    def create_job(
        self,
        *,
        kind: CreateJobRequestKind,
        idempotency_key: typing.Optional[str] = OMIT,
        payment: typing.Optional[ProvidedPayment] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> JobRecord:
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
        JobRecord
            Created (or idempotently returned) job record.

        Examples
        --------
        from fern.execution import CreateJobRequestKind

        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.execution.create_job(
            kind=CreateJobRequestKind.WASM,
        )
        """
        _response = self._raw_client.create_job(
            kind=kind, idempotency_key=idempotency_key, payment=payment, request_options=request_options
        )
        return _response.data

    def get_job_status(self, job_id: str, *, request_options: typing.Optional[RequestOptions] = None) -> JobRecord:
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
        JobRecord
            Job record.

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.execution.get_job_status(
            job_id="job_id",
        )
        """
        _response = self._raw_client.get_job_status(job_id, request_options=request_options)
        return _response.data


class AsyncExecutionClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawExecutionClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawExecutionClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawExecutionClient
        """
        return self._raw_client

    async def execute_wasm(
        self,
        *,
        submission: ExecuteWasmRequestSubmission,
        payment: typing.Optional[ProvidedPayment] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> typing.Dict[str, typing.Any]:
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
        typing.Dict[str, typing.Any]
            Execution result.

        Examples
        --------
        import asyncio

        from fern.execution import ExecuteWasmRequestSubmission

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.execution.execute_wasm(
                submission=ExecuteWasmRequestSubmission(
                    schema_version="schema_version",
                    submission_type="submission_type",
                    workload={"key": "value"},
                    module_bytes_hex="module_bytes_hex",
                ),
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.execute_wasm(
            submission=submission, payment=payment, request_options=request_options
        )
        return _response.data

    async def create_job(
        self,
        *,
        kind: CreateJobRequestKind,
        idempotency_key: typing.Optional[str] = OMIT,
        payment: typing.Optional[ProvidedPayment] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> JobRecord:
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
        JobRecord
            Created (or idempotently returned) job record.

        Examples
        --------
        import asyncio

        from fern.execution import CreateJobRequestKind

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.execution.create_job(
                kind=CreateJobRequestKind.WASM,
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.create_job(
            kind=kind, idempotency_key=idempotency_key, payment=payment, request_options=request_options
        )
        return _response.data

    async def get_job_status(
        self, job_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> JobRecord:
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
        JobRecord
            Job record.

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.execution.get_job_status(
                job_id="job_id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_job_status(job_id, request_options=request_options)
        return _response.data
