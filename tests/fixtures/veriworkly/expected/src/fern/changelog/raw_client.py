

import typing
from json.decoder import JSONDecodeError

from ..core.api_error import ApiError
from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.http_response import AsyncHttpResponse, HttpResponse
from ..core.jsonable_encoder import encode_path_param
from ..core.parse_error import ParsingError
from ..core.pydantic_utilities import parse_obj_as
from ..core.request_options import RequestOptions
from ..errors.bad_request_error import BadRequestError
from ..errors.not_found_error import NotFoundError
from ..errors.unauthorized_error import UnauthorizedError
from ..types.changelog_entry_response import ChangelogEntryResponse
from ..types.changelog_list_response import ChangelogListResponse
from ..types.changelog_stats_response import ChangelogStatsResponse
from ..types.error_response import ErrorResponse
from .types.get_changelog_entries_request_type import GetChangelogEntriesRequestType
from pydantic import ValidationError


class RawChangelogClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._client_wrapper = client_wrapper

    def get_changelog_entries(
        self,
        *,
        type: typing.Optional[GetChangelogEntriesRequestType] = None,
        tag: typing.Optional[str] = None,
        search: typing.Optional[str] = None,
        limit: typing.Optional[int] = None,
        offset: typing.Optional[int] = None,
        page: typing.Optional[int] = None,
        page_size: typing.Optional[int] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[ChangelogListResponse]:
        """
        Fetch published changelog entries, newest first, with optional filtering and pagination.

        This endpoint has no user session of its own: call it with an API key holding the
        `changelog:read` scope, or from a whitelisted first-party origin. A request with neither is
        rejected with `401`.

        Results are cached per query for `CHANGELOG_CACHE_TTL_SECONDS` (default 30 days) and busted
        whenever an admin writes an entry.

        Parameters
        ----------
        type : typing.Optional[GetChangelogEntriesRequestType]
            Filter entries by release type.

        tag : typing.Optional[str]
            Return only entries carrying this tag.

        search : typing.Optional[str]
            Case-insensitive substring match against the entry title and summary.

        limit : typing.Optional[int]
            Items per page. Values above 50 are rejected with `400`.

        offset : typing.Optional[int]
            Number of items to skip. Redundant with `page` — `page` wins if both are sent.

        page : typing.Optional[int]
            1-based page index. An alternative to `offset`.

        page_size : typing.Optional[int]
            Alternative spelling of `limit`. Takes precedence over `limit` when both are sent.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[ChangelogListResponse]
            Changelog entries fetched successfully
        """
        _response = self._client_wrapper.httpx_client.request(
            "api/v1/changelog",
            method="GET",
            params={
                "type": type,
                "tag": tag,
                "search": search,
                "limit": limit,
                "offset": offset,
                "page": page,
                "pageSize": page_size,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    ChangelogListResponse,
                    parse_obj_as(
                        type_=ChangelogListResponse,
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
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    def get_changelog_stats(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[ChangelogStatsResponse]:
        """
        Aggregated release counts by type, the latest published release, and contributor totals
        derived from the pull-request references recorded on each entry.

        Requires the `changelog:read` scope when called with an API key.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[ChangelogStatsResponse]
            Changelog stats fetched successfully
        """
        _response = self._client_wrapper.httpx_client.request(
            "api/v1/changelog/stats",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    ChangelogStatsResponse,
                    parse_obj_as(
                        type_=ChangelogStatsResponse,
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
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    def get_changelog_entry_by_id(
        self, id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[ChangelogEntryResponse]:
        """
        Fetch a single changelog entry by its id. Requires the `changelog:read` scope when called
        with an API key.

        Parameters
        ----------
        id : str
            The changelog entry id.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[ChangelogEntryResponse]
            Changelog entry fetched successfully
        """
        _response = self._client_wrapper.httpx_client.request(
            f"api/v1/changelog/{encode_path_param(id)}",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    ChangelogEntryResponse,
                    parse_obj_as(
                        type_=ChangelogEntryResponse,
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
            if _response.status_code == 404:
                raise NotFoundError(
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


class AsyncRawChangelogClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._client_wrapper = client_wrapper

    async def get_changelog_entries(
        self,
        *,
        type: typing.Optional[GetChangelogEntriesRequestType] = None,
        tag: typing.Optional[str] = None,
        search: typing.Optional[str] = None,
        limit: typing.Optional[int] = None,
        offset: typing.Optional[int] = None,
        page: typing.Optional[int] = None,
        page_size: typing.Optional[int] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[ChangelogListResponse]:
        """
        Fetch published changelog entries, newest first, with optional filtering and pagination.

        This endpoint has no user session of its own: call it with an API key holding the
        `changelog:read` scope, or from a whitelisted first-party origin. A request with neither is
        rejected with `401`.

        Results are cached per query for `CHANGELOG_CACHE_TTL_SECONDS` (default 30 days) and busted
        whenever an admin writes an entry.

        Parameters
        ----------
        type : typing.Optional[GetChangelogEntriesRequestType]
            Filter entries by release type.

        tag : typing.Optional[str]
            Return only entries carrying this tag.

        search : typing.Optional[str]
            Case-insensitive substring match against the entry title and summary.

        limit : typing.Optional[int]
            Items per page. Values above 50 are rejected with `400`.

        offset : typing.Optional[int]
            Number of items to skip. Redundant with `page` — `page` wins if both are sent.

        page : typing.Optional[int]
            1-based page index. An alternative to `offset`.

        page_size : typing.Optional[int]
            Alternative spelling of `limit`. Takes precedence over `limit` when both are sent.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[ChangelogListResponse]
            Changelog entries fetched successfully
        """
        _response = await self._client_wrapper.httpx_client.request(
            "api/v1/changelog",
            method="GET",
            params={
                "type": type,
                "tag": tag,
                "search": search,
                "limit": limit,
                "offset": offset,
                "page": page,
                "pageSize": page_size,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    ChangelogListResponse,
                    parse_obj_as(
                        type_=ChangelogListResponse,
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
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    async def get_changelog_stats(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[ChangelogStatsResponse]:
        """
        Aggregated release counts by type, the latest published release, and contributor totals
        derived from the pull-request references recorded on each entry.

        Requires the `changelog:read` scope when called with an API key.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[ChangelogStatsResponse]
            Changelog stats fetched successfully
        """
        _response = await self._client_wrapper.httpx_client.request(
            "api/v1/changelog/stats",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    ChangelogStatsResponse,
                    parse_obj_as(
                        type_=ChangelogStatsResponse,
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
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    async def get_changelog_entry_by_id(
        self, id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[ChangelogEntryResponse]:
        """
        Fetch a single changelog entry by its id. Requires the `changelog:read` scope when called
        with an API key.

        Parameters
        ----------
        id : str
            The changelog entry id.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[ChangelogEntryResponse]
            Changelog entry fetched successfully
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"api/v1/changelog/{encode_path_param(id)}",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    ChangelogEntryResponse,
                    parse_obj_as(
                        type_=ChangelogEntryResponse,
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
            if _response.status_code == 404:
                raise NotFoundError(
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
