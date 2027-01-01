

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.node_event_envelope import NodeEventEnvelope
from ..types.provided_payment import ProvidedPayment
from ..types.signed_artifact import SignedArtifact
from .raw_client import AsyncRawEventsClient, RawEventsClient
from .types.publish_event_response import PublishEventResponse
from .types.query_events_response import QueryEventsResponse
from .types.verify_curated_list_response import VerifyCuratedListResponse
from .types.verify_nostr_event_response import VerifyNostrEventResponse


OMIT = typing.cast(typing.Any, ...)


class EventsClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawEventsClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawEventsClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawEventsClient
        """
        return self._raw_client

    def publish_event(
        self, *, event: NodeEventEnvelope, request_options: typing.Optional[RequestOptions] = None
    ) -> PublishEventResponse:
        """
        Stores a signed node event in the local event ledger. The event must be signed by the local node key. Maximum content size is 64 KiB. Events are retrievable via `POST /v1/node/events/query`.

        Parameters
        ----------
        event : NodeEventEnvelope

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        PublishEventResponse
            Event accepted and stored.

        Examples
        --------
        from fern import FernApi, NodeEventEnvelope

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.events.publish_event(
            event=NodeEventEnvelope(
                id="id",
                pubkey="pubkey",
                created_at=1000000,
                kind="kind",
                tags=[["tags"]],
                content="content",
                sig="sig",
            ),
        )
        """
        _response = self._raw_client.publish_event(event=event, request_options=request_options)
        return _response.data

    def query_events(
        self,
        *,
        kinds: typing.Sequence[str],
        limit: typing.Optional[int] = OMIT,
        payment: typing.Optional[ProvidedPayment] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> QueryEventsResponse:
        """
        Returns stored node events matching the requested `kinds`. Results are ordered by `created_at` descending. The default page size is 100 and the hard maximum is 500.

        Parameters
        ----------
        kinds : typing.Sequence[str]
            Event kind strings to filter by (maximum 100 kinds per request).

        limit : typing.Optional[int]
            Maximum number of events to return (default 100, max 500).

        payment : typing.Optional[ProvidedPayment]
            Optional payment token if the provider charges for queries.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        QueryEventsResponse
            Matching events.

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.events.query_events(
            kinds=["froglet.deal.created", "froglet.deal.succeeded"],
        )
        """
        _response = self._raw_client.query_events(
            kinds=kinds, limit=limit, payment=payment, request_options=request_options
        )
        return _response.data

    def verify_curated_list(
        self, *, curated_list: SignedArtifact, request_options: typing.Optional[RequestOptions] = None
    ) -> VerifyCuratedListResponse:
        """
        Verifies the signature and structure of a curator-signed list of provider IDs. Returns the list hash, curator identity, and expiry.

        Parameters
        ----------
        curated_list : SignedArtifact

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        VerifyCuratedListResponse
            Verification result.

        Examples
        --------
        from fern import FernApi, SignedArtifact

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.events.verify_curated_list(
            curated_list=SignedArtifact(
                artifact_type="deal",
                schema_version="froglet/v1",
                signer="abcd1234...",
                created_at=1000000,
                payload_hash="payload_hash",
                payload={"key": "value"},
                signature="signature",
            ),
        )
        """
        _response = self._raw_client.verify_curated_list(curated_list=curated_list, request_options=request_options)
        return _response.data

    def verify_nostr_event(
        self, *, event: typing.Dict[str, typing.Any], request_options: typing.Optional[RequestOptions] = None
    ) -> VerifyNostrEventResponse:
        """
        Verifies the BIP-340 Schnorr signature on a Nostr event and validates the event ID. Returns the event ID, pubkey, and kind on success.

        Parameters
        ----------
        event : typing.Dict[str, typing.Any]
            A NIP-01 Nostr event object.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        VerifyNostrEventResponse
            Verification result.

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.events.verify_nostr_event(
            event={"key": "value"},
        )
        """
        _response = self._raw_client.verify_nostr_event(event=event, request_options=request_options)
        return _response.data


class AsyncEventsClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawEventsClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawEventsClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawEventsClient
        """
        return self._raw_client

    async def publish_event(
        self, *, event: NodeEventEnvelope, request_options: typing.Optional[RequestOptions] = None
    ) -> PublishEventResponse:
        """
        Stores a signed node event in the local event ledger. The event must be signed by the local node key. Maximum content size is 64 KiB. Events are retrievable via `POST /v1/node/events/query`.

        Parameters
        ----------
        event : NodeEventEnvelope

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        PublishEventResponse
            Event accepted and stored.

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi, NodeEventEnvelope

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.events.publish_event(
                event=NodeEventEnvelope(
                    id="id",
                    pubkey="pubkey",
                    created_at=1000000,
                    kind="kind",
                    tags=[["tags"]],
                    content="content",
                    sig="sig",
                ),
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.publish_event(event=event, request_options=request_options)
        return _response.data

    async def query_events(
        self,
        *,
        kinds: typing.Sequence[str],
        limit: typing.Optional[int] = OMIT,
        payment: typing.Optional[ProvidedPayment] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> QueryEventsResponse:
        """
        Returns stored node events matching the requested `kinds`. Results are ordered by `created_at` descending. The default page size is 100 and the hard maximum is 500.

        Parameters
        ----------
        kinds : typing.Sequence[str]
            Event kind strings to filter by (maximum 100 kinds per request).

        limit : typing.Optional[int]
            Maximum number of events to return (default 100, max 500).

        payment : typing.Optional[ProvidedPayment]
            Optional payment token if the provider charges for queries.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        QueryEventsResponse
            Matching events.

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.events.query_events(
                kinds=["froglet.deal.created", "froglet.deal.succeeded"],
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.query_events(
            kinds=kinds, limit=limit, payment=payment, request_options=request_options
        )
        return _response.data

    async def verify_curated_list(
        self, *, curated_list: SignedArtifact, request_options: typing.Optional[RequestOptions] = None
    ) -> VerifyCuratedListResponse:
        """
        Verifies the signature and structure of a curator-signed list of provider IDs. Returns the list hash, curator identity, and expiry.

        Parameters
        ----------
        curated_list : SignedArtifact

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        VerifyCuratedListResponse
            Verification result.

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi, SignedArtifact

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.events.verify_curated_list(
                curated_list=SignedArtifact(
                    artifact_type="deal",
                    schema_version="froglet/v1",
                    signer="abcd1234...",
                    created_at=1000000,
                    payload_hash="payload_hash",
                    payload={"key": "value"},
                    signature="signature",
                ),
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.verify_curated_list(
            curated_list=curated_list, request_options=request_options
        )
        return _response.data

    async def verify_nostr_event(
        self, *, event: typing.Dict[str, typing.Any], request_options: typing.Optional[RequestOptions] = None
    ) -> VerifyNostrEventResponse:
        """
        Verifies the BIP-340 Schnorr signature on a Nostr event and validates the event ID. Returns the event ID, pubkey, and kind on success.

        Parameters
        ----------
        event : typing.Dict[str, typing.Any]
            A NIP-01 Nostr event object.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        VerifyNostrEventResponse
            Verification result.

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.events.verify_nostr_event(
                event={"key": "value"},
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.verify_nostr_event(event=event, request_options=request_options)
        return _response.data
