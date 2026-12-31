

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.provided_payment import ProvidedPayment
from .raw_client import AsyncRawDealsRuntimeClient, RawDealsRuntimeClient
from .types.runtime_archive_subject_request_subject_kind import RuntimeArchiveSubjectRequestSubjectKind
from .types.runtime_archive_subject_response import RuntimeArchiveSubjectResponse
from .types.runtime_create_deal_request_kind import RuntimeCreateDealRequestKind
from .types.runtime_create_deal_request_provider import RuntimeCreateDealRequestProvider
from .types.runtime_create_deal_request_submission import RuntimeCreateDealRequestSubmission
from .types.runtime_create_deal_response import RuntimeCreateDealResponse
from .types.runtime_find_invocation_response import RuntimeFindInvocationResponse
from .types.runtime_get_deal_response import RuntimeGetDealResponse


OMIT = typing.cast(typing.Any, ...)


class DealsRuntimeClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawDealsRuntimeClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawDealsRuntimeClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawDealsRuntimeClient
        """
        return self._raw_client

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
    ) -> RuntimeFindInvocationResponse:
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
        RuntimeFindInvocationResponse
            Saved invocation; payment_intent is null and no new work is admitted.

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.deals_runtime.runtime_find_invocation(
            idempotency_key="idempotency_key",
            service_id="service_id",
            input_hash="input_hash",
        )
        """
        _response = self._raw_client.runtime_find_invocation(
            idempotency_key=idempotency_key,
            service_id=service_id,
            input_hash=input_hash,
            provider_id=provider_id,
            provider_url=provider_url,
            max_price_sats=max_price_sats,
            request_options=request_options,
        )
        return _response.data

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
    ) -> RuntimeCreateDealResponse:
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
        RuntimeCreateDealResponse
            Deal created. Includes quote, deal record, and optional payment intent.

        Examples
        --------
        from fern.deals_runtime import (
            RuntimeCreateDealRequestKind,
            RuntimeCreateDealRequestProvider,
        )

        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.deals_runtime.runtime_create_deal(
            provider=RuntimeCreateDealRequestProvider(),
            offer_id="offer_id",
            runtime_create_deal_request_kind=RuntimeCreateDealRequestKind.CONFIDENTIAL_SERVICE,
        )
        """
        _response = self._raw_client.runtime_create_deal(
            provider=provider,
            offer_id=offer_id,
            runtime_create_deal_request_kind=runtime_create_deal_request_kind,
            max_price_sats=max_price_sats,
            idempotency_key=idempotency_key,
            payment=payment,
            execution=execution,
            runtime_create_deal_request_submission=runtime_create_deal_request_submission,
            kinds=kinds,
            limit=limit,
            confidential_session_hash=confidential_session_hash,
            service_id=service_id,
            request_envelope=request_envelope,
            request_options=request_options,
        )
        return _response.data

    def runtime_get_deal(
        self, deal_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> RuntimeGetDealResponse:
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
        RuntimeGetDealResponse
            Requester deal record.

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.deals_runtime.runtime_get_deal(
            deal_id="deal_id",
        )
        """
        _response = self._raw_client.runtime_get_deal(deal_id, request_options=request_options)
        return _response.data

    def runtime_archive_subject(
        self,
        subject_kind: RuntimeArchiveSubjectRequestSubjectKind,
        subject_id: str,
        *,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> RuntimeArchiveSubjectResponse:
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
        RuntimeArchiveSubjectResponse
            Archive export.

        Examples
        --------
        from fern.deals_runtime import RuntimeArchiveSubjectRequestSubjectKind

        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.deals_runtime.runtime_archive_subject(
            subject_kind=RuntimeArchiveSubjectRequestSubjectKind.DEAL,
            subject_id="subject_id",
        )
        """
        _response = self._raw_client.runtime_archive_subject(subject_kind, subject_id, request_options=request_options)
        return _response.data


class AsyncDealsRuntimeClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawDealsRuntimeClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawDealsRuntimeClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawDealsRuntimeClient
        """
        return self._raw_client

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
    ) -> RuntimeFindInvocationResponse:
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
        RuntimeFindInvocationResponse
            Saved invocation; payment_intent is null and no new work is admitted.

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.deals_runtime.runtime_find_invocation(
                idempotency_key="idempotency_key",
                service_id="service_id",
                input_hash="input_hash",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.runtime_find_invocation(
            idempotency_key=idempotency_key,
            service_id=service_id,
            input_hash=input_hash,
            provider_id=provider_id,
            provider_url=provider_url,
            max_price_sats=max_price_sats,
            request_options=request_options,
        )
        return _response.data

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
    ) -> RuntimeCreateDealResponse:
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
        RuntimeCreateDealResponse
            Deal created. Includes quote, deal record, and optional payment intent.

        Examples
        --------
        import asyncio

        from fern.deals_runtime import (
            RuntimeCreateDealRequestKind,
            RuntimeCreateDealRequestProvider,
        )

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.deals_runtime.runtime_create_deal(
                provider=RuntimeCreateDealRequestProvider(),
                offer_id="offer_id",
                runtime_create_deal_request_kind=RuntimeCreateDealRequestKind.CONFIDENTIAL_SERVICE,
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.runtime_create_deal(
            provider=provider,
            offer_id=offer_id,
            runtime_create_deal_request_kind=runtime_create_deal_request_kind,
            max_price_sats=max_price_sats,
            idempotency_key=idempotency_key,
            payment=payment,
            execution=execution,
            runtime_create_deal_request_submission=runtime_create_deal_request_submission,
            kinds=kinds,
            limit=limit,
            confidential_session_hash=confidential_session_hash,
            service_id=service_id,
            request_envelope=request_envelope,
            request_options=request_options,
        )
        return _response.data

    async def runtime_get_deal(
        self, deal_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> RuntimeGetDealResponse:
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
        RuntimeGetDealResponse
            Requester deal record.

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.deals_runtime.runtime_get_deal(
                deal_id="deal_id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.runtime_get_deal(deal_id, request_options=request_options)
        return _response.data

    async def runtime_archive_subject(
        self,
        subject_kind: RuntimeArchiveSubjectRequestSubjectKind,
        subject_id: str,
        *,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> RuntimeArchiveSubjectResponse:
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
        RuntimeArchiveSubjectResponse
            Archive export.

        Examples
        --------
        import asyncio

        from fern.deals_runtime import RuntimeArchiveSubjectRequestSubjectKind

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.deals_runtime.runtime_archive_subject(
                subject_kind=RuntimeArchiveSubjectRequestSubjectKind.DEAL,
                subject_id="subject_id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.runtime_archive_subject(
            subject_kind, subject_id, request_options=request_options
        )
        return _response.data
