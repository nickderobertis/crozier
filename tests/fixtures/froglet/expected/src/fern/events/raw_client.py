

import typing
from json.decoder import JSONDecodeError

from ..core.api_error import ApiError
from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.http_response import AsyncHttpResponse, HttpResponse
from ..core.parse_error import ParsingError
from ..core.pydantic_utilities import parse_obj_as
from ..core.request_options import RequestOptions
from ..core.serialization import convert_and_respect_annotation_metadata
from ..errors.bad_request_error import BadRequestError
from ..types.node_event_envelope import NodeEventEnvelope
from ..types.provided_payment import ProvidedPayment
from ..types.signed_artifact import SignedArtifact
from .types.publish_event_response import PublishEventResponse
from .types.query_events_response import QueryEventsResponse
from .types.verify_curated_list_response import VerifyCuratedListResponse
from .types.verify_nostr_event_response import VerifyNostrEventResponse
from pydantic import ValidationError


OMIT = typing.cast(typing.Any, ...)


class RawEventsClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._client_wrapper = client_wrapper

    def publish_event(
        self, *, event: NodeEventEnvelope, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[PublishEventResponse]:
        """
        Stores a signed node event in the local event ledger. The event must be signed by the local node key. Maximum content size is 64 KiB. Events are retrievable via `POST /v1/node/events/query`.

        Parameters
        ----------
        event : NodeEventEnvelope

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[PublishEventResponse]
            Event accepted and stored.
        """
        _response = self._client_wrapper.httpx_client.request(
            "v1/node/events/publish",
            method="POST",
            json={
                "event": convert_and_respect_annotation_metadata(
                    object_=event, annotation=NodeEventEnvelope, direction="write"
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
                    PublishEventResponse,
                    parse_obj_as(
                        type_=PublishEventResponse,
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
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    def query_events(
        self,
        *,
        kinds: typing.Sequence[str],
        limit: typing.Optional[int] = OMIT,
        payment: typing.Optional[ProvidedPayment] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[QueryEventsResponse]:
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
        HttpResponse[QueryEventsResponse]
            Matching events.
        """
        _response = self._client_wrapper.httpx_client.request(
            "v1/node/events/query",
            method="POST",
            json={
                "kinds": kinds,
                "limit": limit,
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
                    QueryEventsResponse,
                    parse_obj_as(
                        type_=QueryEventsResponse,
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
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    def verify_curated_list(
        self, *, curated_list: SignedArtifact, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[VerifyCuratedListResponse]:
        """
        Verifies the signature and structure of a curator-signed list of provider IDs. Returns the list hash, curator identity, and expiry.

        Parameters
        ----------
        curated_list : SignedArtifact

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[VerifyCuratedListResponse]
            Verification result.
        """
        _response = self._client_wrapper.httpx_client.request(
            "v1/curated-lists/verify",
            method="POST",
            json={
                "curated_list": convert_and_respect_annotation_metadata(
                    object_=curated_list, annotation=SignedArtifact, direction="write"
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
                    VerifyCuratedListResponse,
                    parse_obj_as(
                        type_=VerifyCuratedListResponse,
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
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    def verify_nostr_event(
        self, *, event: typing.Dict[str, typing.Any], request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[VerifyNostrEventResponse]:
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
        HttpResponse[VerifyNostrEventResponse]
            Verification result.
        """
        _response = self._client_wrapper.httpx_client.request(
            "v1/nostr/events/verify",
            method="POST",
            json={
                "event": event,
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
                    VerifyNostrEventResponse,
                    parse_obj_as(
                        type_=VerifyNostrEventResponse,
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
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)


class AsyncRawEventsClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._client_wrapper = client_wrapper

    async def publish_event(
        self, *, event: NodeEventEnvelope, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[PublishEventResponse]:
        """
        Stores a signed node event in the local event ledger. The event must be signed by the local node key. Maximum content size is 64 KiB. Events are retrievable via `POST /v1/node/events/query`.

        Parameters
        ----------
        event : NodeEventEnvelope

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[PublishEventResponse]
            Event accepted and stored.
        """
        _response = await self._client_wrapper.httpx_client.request(
            "v1/node/events/publish",
            method="POST",
            json={
                "event": convert_and_respect_annotation_metadata(
                    object_=event, annotation=NodeEventEnvelope, direction="write"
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
                    PublishEventResponse,
                    parse_obj_as(
                        type_=PublishEventResponse,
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
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    async def query_events(
        self,
        *,
        kinds: typing.Sequence[str],
        limit: typing.Optional[int] = OMIT,
        payment: typing.Optional[ProvidedPayment] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[QueryEventsResponse]:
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
        AsyncHttpResponse[QueryEventsResponse]
            Matching events.
        """
        _response = await self._client_wrapper.httpx_client.request(
            "v1/node/events/query",
            method="POST",
            json={
                "kinds": kinds,
                "limit": limit,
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
                    QueryEventsResponse,
                    parse_obj_as(
                        type_=QueryEventsResponse,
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
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    async def verify_curated_list(
        self, *, curated_list: SignedArtifact, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[VerifyCuratedListResponse]:
        """
        Verifies the signature and structure of a curator-signed list of provider IDs. Returns the list hash, curator identity, and expiry.

        Parameters
        ----------
        curated_list : SignedArtifact

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[VerifyCuratedListResponse]
            Verification result.
        """
        _response = await self._client_wrapper.httpx_client.request(
            "v1/curated-lists/verify",
            method="POST",
            json={
                "curated_list": convert_and_respect_annotation_metadata(
                    object_=curated_list, annotation=SignedArtifact, direction="write"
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
                    VerifyCuratedListResponse,
                    parse_obj_as(
                        type_=VerifyCuratedListResponse,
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
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    async def verify_nostr_event(
        self, *, event: typing.Dict[str, typing.Any], request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[VerifyNostrEventResponse]:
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
        AsyncHttpResponse[VerifyNostrEventResponse]
            Verification result.
        """
        _response = await self._client_wrapper.httpx_client.request(
            "v1/nostr/events/verify",
            method="POST",
            json={
                "event": event,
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
                    VerifyNostrEventResponse,
                    parse_obj_as(
                        type_=VerifyNostrEventResponse,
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
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)
