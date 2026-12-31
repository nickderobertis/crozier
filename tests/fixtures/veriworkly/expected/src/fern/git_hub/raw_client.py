

import typing
from json.decoder import JSONDecodeError

from ..core.api_error import ApiError
from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.http_response import AsyncHttpResponse, HttpResponse
from ..core.parse_error import ParsingError
from ..core.pydantic_utilities import parse_obj_as
from ..core.request_options import RequestOptions
from ..errors.bad_gateway_error import BadGatewayError
from ..errors.bad_request_error import BadRequestError
from ..errors.conflict_error import ConflictError
from ..errors.forbidden_error import ForbiddenError
from ..errors.unauthorized_error import UnauthorizedError
from ..types.error_response import ErrorResponse
from ..types.generic_success_response import GenericSuccessResponse
from ..types.git_hub_issues_response import GitHubIssuesResponse
from ..types.git_hub_stats_response import GitHubStatsResponse
from .types.get_git_hub_issues_request_kind import GetGitHubIssuesRequestKind
from .types.get_git_hub_issues_request_status import GetGitHubIssuesRequestStatus
from pydantic import ValidationError


class RawGitHubClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._client_wrapper = client_wrapper

    def get_git_hub_stats(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[GitHubStatsResponse]:
        """
        Fetch aggregated issue and pull-request statistics for the configured repository, as of the
        last sync. Served from the last synced snapshot, not live from GitHub — `syncedAt` tells you
        how fresh it is. Cached for 12 hours.

        This endpoint has no user session of its own: call it with an API key holding the
        `github:read` scope, or from a whitelisted first-party origin. A request with neither is
        rejected with `401`.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[GitHubStatsResponse]
            GitHub stats fetched successfully
        """
        _response = self._client_wrapper.httpx_client.request(
            "api/v1/github/stats",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    GitHubStatsResponse,
                    parse_obj_as(
                        type_=GitHubStatsResponse,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    def get_git_hub_issues(
        self,
        *,
        status: typing.Optional[GetGitHubIssuesRequestStatus] = None,
        kind: typing.Optional[GetGitHubIssuesRequestKind] = None,
        limit: typing.Optional[int] = None,
        offset: typing.Optional[int] = None,
        page: typing.Optional[int] = None,
        page_size: typing.Optional[int] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[GitHubIssuesResponse]:
        """
        Fetch paginated GitHub issues and pull requests with optional filters, from the last synced
        snapshot rather than live from GitHub. Ordered by most recently updated. Returns an empty
        page when no sync has run yet.

        Requires the `github:read` scope when called with an API key.

        Parameters
        ----------
        status : typing.Optional[GetGitHubIssuesRequestStatus]
            Derived at sync time — closed items and items labelled `done` map to `done`; items
            labelled `in-progress`, `in progress`, or `active` map to `in-progress`; everything else
            is `todo`.

        kind : typing.Optional[GetGitHubIssuesRequestKind]
            `all` is equivalent to omitting the filter.

        limit : typing.Optional[int]
            Items per page. Values above 50 are rejected with `400`.

        offset : typing.Optional[int]

        page : typing.Optional[int]
            1-based page index. An alternative to `offset`.

        page_size : typing.Optional[int]
            Alternative spelling of `limit`. Takes precedence over `limit` when both are sent.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[GitHubIssuesResponse]
            GitHub issues fetched successfully
        """
        _response = self._client_wrapper.httpx_client.request(
            "api/v1/github/issues",
            method="GET",
            params={
                "status": status,
                "kind": kind,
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
                    GitHubIssuesResponse,
                    parse_obj_as(
                        type_=GitHubIssuesResponse,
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

    def sync_git_hub_stats(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[GenericSuccessResponse]:
        """
        Manually triggers a GitHub sync. **Administrators only** — the caller's session email must
        match the configured `ADMIN_EMAIL`; an API key cannot reach this route.

        Incremental by default: only issues updated since the last sync are refetched. The run is
        guarded by a 10-minute Redis lock, so a concurrent attempt fails with `409` rather than
        double-syncing. The response is the updated sync record.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[GenericSuccessResponse]
            Manual GitHub sync completed successfully
        """
        _response = self._client_wrapper.httpx_client.request(
            "api/v1/github/admin/sync",
            method="POST",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    GenericSuccessResponse,
                    parse_obj_as(
                        type_=GenericSuccessResponse,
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
            if _response.status_code == 403:
                raise ForbiddenError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ErrorResponse,
                        parse_obj_as(
                            type_=ErrorResponse,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 409:
                raise ConflictError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ErrorResponse,
                        parse_obj_as(
                            type_=ErrorResponse,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 502:
                raise BadGatewayError(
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


class AsyncRawGitHubClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._client_wrapper = client_wrapper

    async def get_git_hub_stats(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[GitHubStatsResponse]:
        """
        Fetch aggregated issue and pull-request statistics for the configured repository, as of the
        last sync. Served from the last synced snapshot, not live from GitHub — `syncedAt` tells you
        how fresh it is. Cached for 12 hours.

        This endpoint has no user session of its own: call it with an API key holding the
        `github:read` scope, or from a whitelisted first-party origin. A request with neither is
        rejected with `401`.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[GitHubStatsResponse]
            GitHub stats fetched successfully
        """
        _response = await self._client_wrapper.httpx_client.request(
            "api/v1/github/stats",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    GitHubStatsResponse,
                    parse_obj_as(
                        type_=GitHubStatsResponse,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    async def get_git_hub_issues(
        self,
        *,
        status: typing.Optional[GetGitHubIssuesRequestStatus] = None,
        kind: typing.Optional[GetGitHubIssuesRequestKind] = None,
        limit: typing.Optional[int] = None,
        offset: typing.Optional[int] = None,
        page: typing.Optional[int] = None,
        page_size: typing.Optional[int] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[GitHubIssuesResponse]:
        """
        Fetch paginated GitHub issues and pull requests with optional filters, from the last synced
        snapshot rather than live from GitHub. Ordered by most recently updated. Returns an empty
        page when no sync has run yet.

        Requires the `github:read` scope when called with an API key.

        Parameters
        ----------
        status : typing.Optional[GetGitHubIssuesRequestStatus]
            Derived at sync time — closed items and items labelled `done` map to `done`; items
            labelled `in-progress`, `in progress`, or `active` map to `in-progress`; everything else
            is `todo`.

        kind : typing.Optional[GetGitHubIssuesRequestKind]
            `all` is equivalent to omitting the filter.

        limit : typing.Optional[int]
            Items per page. Values above 50 are rejected with `400`.

        offset : typing.Optional[int]

        page : typing.Optional[int]
            1-based page index. An alternative to `offset`.

        page_size : typing.Optional[int]
            Alternative spelling of `limit`. Takes precedence over `limit` when both are sent.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[GitHubIssuesResponse]
            GitHub issues fetched successfully
        """
        _response = await self._client_wrapper.httpx_client.request(
            "api/v1/github/issues",
            method="GET",
            params={
                "status": status,
                "kind": kind,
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
                    GitHubIssuesResponse,
                    parse_obj_as(
                        type_=GitHubIssuesResponse,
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

    async def sync_git_hub_stats(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[GenericSuccessResponse]:
        """
        Manually triggers a GitHub sync. **Administrators only** — the caller's session email must
        match the configured `ADMIN_EMAIL`; an API key cannot reach this route.

        Incremental by default: only issues updated since the last sync are refetched. The run is
        guarded by a 10-minute Redis lock, so a concurrent attempt fails with `409` rather than
        double-syncing. The response is the updated sync record.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[GenericSuccessResponse]
            Manual GitHub sync completed successfully
        """
        _response = await self._client_wrapper.httpx_client.request(
            "api/v1/github/admin/sync",
            method="POST",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    GenericSuccessResponse,
                    parse_obj_as(
                        type_=GenericSuccessResponse,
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
            if _response.status_code == 403:
                raise ForbiddenError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ErrorResponse,
                        parse_obj_as(
                            type_=ErrorResponse,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 409:
                raise ConflictError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ErrorResponse,
                        parse_obj_as(
                            type_=ErrorResponse,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 502:
                raise BadGatewayError(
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
