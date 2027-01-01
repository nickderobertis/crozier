

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.deal_record import DealRecord
from ..types.provided_payment import ProvidedPayment
from ..types.signed_artifact import SignedArtifact
from .raw_client import AsyncRawDealsProviderClient, RawDealsProviderClient
from .types.create_deal_request_kind import CreateDealRequestKind
from .types.create_deal_request_submission import CreateDealRequestSubmission
from .types.create_quote_request_kind import CreateQuoteRequestKind
from .types.create_quote_request_submission import CreateQuoteRequestSubmission
from .types.create_quote_response import CreateQuoteResponse


OMIT = typing.cast(typing.Any, ...)


class DealsProviderClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawDealsProviderClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawDealsProviderClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawDealsProviderClient
        """
        return self._raw_client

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
    ) -> CreateQuoteResponse:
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
        CreateQuoteResponse
            Signed quote artifact.

        Examples
        --------
        from fern.deals_provider import CreateQuoteRequestKind

        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.deals_provider.create_quote(
            offer_id="service.echo",
            requester_id="requester_id",
            create_quote_request_kind=CreateQuoteRequestKind.CONFIDENTIAL_SERVICE,
        )
        """
        _response = self._raw_client.create_quote(
            offer_id=offer_id,
            requester_id=requester_id,
            create_quote_request_kind=create_quote_request_kind,
            max_price_sats=max_price_sats,
            execution=execution,
            create_quote_request_submission=create_quote_request_submission,
            kinds=kinds,
            limit=limit,
            confidential_session_hash=confidential_session_hash,
            service_id=service_id,
            request_envelope=request_envelope,
            request_options=request_options,
        )
        return _response.data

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
    ) -> DealRecord:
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
        DealRecord
            Deal record (may be new or idempotently returned).

        Examples
        --------
        from fern.deals_provider import CreateDealRequestKind

        from fern import FernApi, SignedArtifact

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.deals_provider.create_deal(
            quote=SignedArtifact(
                artifact_type="deal",
                schema_version="froglet/v1",
                signer="abcd1234...",
                created_at=1000000,
                payload_hash="payload_hash",
                payload={"key": "value"},
                signature="signature",
            ),
            deal=SignedArtifact(
                artifact_type="deal",
                schema_version="froglet/v1",
                signer="abcd1234...",
                created_at=1000000,
                payload_hash="payload_hash",
                payload={"key": "value"},
                signature="signature",
            ),
            create_deal_request_kind=CreateDealRequestKind.CONFIDENTIAL_SERVICE,
        )
        """
        _response = self._raw_client.create_deal(
            quote=quote,
            deal=deal,
            create_deal_request_kind=create_deal_request_kind,
            idempotency_key=idempotency_key,
            payment=payment,
            execution=execution,
            create_deal_request_submission=create_deal_request_submission,
            kinds=kinds,
            limit=limit,
            confidential_session_hash=confidential_session_hash,
            service_id=service_id,
            request_envelope=request_envelope,
            request_options=request_options,
        )
        return _response.data

    def get_deal_status(self, deal_id: str, *, request_options: typing.Optional[RequestOptions] = None) -> DealRecord:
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
        DealRecord
            Deal record.

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.deals_provider.get_deal_status(
            deal_id="deal_id",
        )
        """
        _response = self._raw_client.get_deal_status(deal_id, request_options=request_options)
        return _response.data


class AsyncDealsProviderClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawDealsProviderClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawDealsProviderClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawDealsProviderClient
        """
        return self._raw_client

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
    ) -> CreateQuoteResponse:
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
        CreateQuoteResponse
            Signed quote artifact.

        Examples
        --------
        import asyncio

        from fern.deals_provider import CreateQuoteRequestKind

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.deals_provider.create_quote(
                offer_id="service.echo",
                requester_id="requester_id",
                create_quote_request_kind=CreateQuoteRequestKind.CONFIDENTIAL_SERVICE,
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.create_quote(
            offer_id=offer_id,
            requester_id=requester_id,
            create_quote_request_kind=create_quote_request_kind,
            max_price_sats=max_price_sats,
            execution=execution,
            create_quote_request_submission=create_quote_request_submission,
            kinds=kinds,
            limit=limit,
            confidential_session_hash=confidential_session_hash,
            service_id=service_id,
            request_envelope=request_envelope,
            request_options=request_options,
        )
        return _response.data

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
    ) -> DealRecord:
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
        DealRecord
            Deal record (may be new or idempotently returned).

        Examples
        --------
        import asyncio

        from fern.deals_provider import CreateDealRequestKind

        from fern import AsyncFernApi, SignedArtifact

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.deals_provider.create_deal(
                quote=SignedArtifact(
                    artifact_type="deal",
                    schema_version="froglet/v1",
                    signer="abcd1234...",
                    created_at=1000000,
                    payload_hash="payload_hash",
                    payload={"key": "value"},
                    signature="signature",
                ),
                deal=SignedArtifact(
                    artifact_type="deal",
                    schema_version="froglet/v1",
                    signer="abcd1234...",
                    created_at=1000000,
                    payload_hash="payload_hash",
                    payload={"key": "value"},
                    signature="signature",
                ),
                create_deal_request_kind=CreateDealRequestKind.CONFIDENTIAL_SERVICE,
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.create_deal(
            quote=quote,
            deal=deal,
            create_deal_request_kind=create_deal_request_kind,
            idempotency_key=idempotency_key,
            payment=payment,
            execution=execution,
            create_deal_request_submission=create_deal_request_submission,
            kinds=kinds,
            limit=limit,
            confidential_session_hash=confidential_session_hash,
            service_id=service_id,
            request_envelope=request_envelope,
            request_options=request_options,
        )
        return _response.data

    async def get_deal_status(
        self, deal_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> DealRecord:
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
        DealRecord
            Deal record.

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.deals_provider.get_deal_status(
                deal_id="deal_id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_deal_status(deal_id, request_options=request_options)
        return _response.data
