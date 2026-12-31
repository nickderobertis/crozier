

import typing
from json.decoder import JSONDecodeError

from ..core.api_error import ApiError
from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.http_response import AsyncHttpResponse, HttpResponse
from ..core.jsonable_encoder import encode_path_param
from ..core.parse_error import ParsingError
from ..core.pydantic_utilities import parse_obj_as
from ..core.request_options import RequestOptions
from ..errors.internal_server_error import InternalServerError
from ..errors.not_found_error import NotFoundError
from ..types.signed_artifact import SignedArtifact
from .types.get_artifact_feed_response import GetArtifactFeedResponse
from pydantic import ValidationError


class RawFeedArtifactsClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._client_wrapper = client_wrapper

    def get_artifact_feed(
        self,
        *,
        cursor: typing.Optional[int] = None,
        limit: typing.Optional[int] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[GetArtifactFeedResponse]:
        """
        Returns a cursor-paginated feed of all artifacts written to this node's ledger (deals, quotes, receipts, offers, etc.). Use the `next_cursor` value from a response as the `cursor` parameter on the next request to page forward. When `has_more` is `false` you have reached the end of the feed.

        Parameters
        ----------
        cursor : typing.Optional[int]
            Opaque integer cursor from a previous response's `next_cursor` field. Omit (or pass `0`) to start from the beginning of the feed.

        limit : typing.Optional[int]
            Maximum number of artifacts per page. Server may apply a lower cap.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[GetArtifactFeedResponse]
            Feed page.
        """
        _response = self._client_wrapper.httpx_client.request(
            "v1/feed",
            method="GET",
            params={
                "cursor": cursor,
                "limit": limit,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    GetArtifactFeedResponse,
                    parse_obj_as(
                        type_=GetArtifactFeedResponse,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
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

    def get_artifact(
        self, artifact_hash: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[SignedArtifact]:
        """
        Returns the full signed artifact document identified by its SHA-256 hash. The hash is the `hash` field of the `SignedArtifact` envelope.

        Parameters
        ----------
        artifact_hash : str
            SHA-256 hex digest of the artifact (the `hash` field of the SignedArtifact).

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[SignedArtifact]
            Signed artifact.
        """
        _response = self._client_wrapper.httpx_client.request(
            f"v1/artifacts/{encode_path_param(artifact_hash)}",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    SignedArtifact,
                    parse_obj_as(
                        type_=SignedArtifact,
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


class AsyncRawFeedArtifactsClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._client_wrapper = client_wrapper

    async def get_artifact_feed(
        self,
        *,
        cursor: typing.Optional[int] = None,
        limit: typing.Optional[int] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[GetArtifactFeedResponse]:
        """
        Returns a cursor-paginated feed of all artifacts written to this node's ledger (deals, quotes, receipts, offers, etc.). Use the `next_cursor` value from a response as the `cursor` parameter on the next request to page forward. When `has_more` is `false` you have reached the end of the feed.

        Parameters
        ----------
        cursor : typing.Optional[int]
            Opaque integer cursor from a previous response's `next_cursor` field. Omit (or pass `0`) to start from the beginning of the feed.

        limit : typing.Optional[int]
            Maximum number of artifacts per page. Server may apply a lower cap.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[GetArtifactFeedResponse]
            Feed page.
        """
        _response = await self._client_wrapper.httpx_client.request(
            "v1/feed",
            method="GET",
            params={
                "cursor": cursor,
                "limit": limit,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    GetArtifactFeedResponse,
                    parse_obj_as(
                        type_=GetArtifactFeedResponse,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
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

    async def get_artifact(
        self, artifact_hash: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[SignedArtifact]:
        """
        Returns the full signed artifact document identified by its SHA-256 hash. The hash is the `hash` field of the `SignedArtifact` envelope.

        Parameters
        ----------
        artifact_hash : str
            SHA-256 hex digest of the artifact (the `hash` field of the SignedArtifact).

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[SignedArtifact]
            Signed artifact.
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"v1/artifacts/{encode_path_param(artifact_hash)}",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    SignedArtifact,
                    parse_obj_as(
                        type_=SignedArtifact,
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
