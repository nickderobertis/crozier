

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
from ..types.error_response import ErrorResponse
from ..types.roadmap_feature_response import RoadmapFeatureResponse
from ..types.roadmap_list_response import RoadmapListResponse
from ..types.roadmap_stats_response import RoadmapStatsResponse
from .types.get_roadmap_request_sort import GetRoadmapRequestSort
from .types.get_roadmap_request_status import GetRoadmapRequestStatus
from pydantic import ValidationError


class RawRoadmapClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._client_wrapper = client_wrapper

    def get_roadmap(
        self,
        *,
        status: typing.Optional[GetRoadmapRequestStatus] = None,
        sort: typing.Optional[GetRoadmapRequestSort] = None,
        limit: typing.Optional[int] = None,
        offset: typing.Optional[int] = None,
        page: typing.Optional[int] = None,
        page_size: typing.Optional[int] = None,
        exclude_id: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[RoadmapListResponse]:
        """
        Fetch roadmap features with optional filtering, sorting, and pagination.

        This endpoint has no user session of its own: call it with an API key holding the
        `roadmap:read` scope, or from a whitelisted first-party origin. A request with neither is
        rejected with `401`.

        Parameters
        ----------
        status : typing.Optional[GetRoadmapRequestStatus]
            Filter features by status

        sort : typing.Optional[GetRoadmapRequestSort]
            Sort order. `recently-completed` orders by completion date (nulls last), then by last
            update.

        limit : typing.Optional[int]
            Items per page. Values above 50 are rejected with `400`.

        offset : typing.Optional[int]
            Number of items to skip. Mutually redundant with `page` — `page` wins if both are sent.

        page : typing.Optional[int]
            1-based page index. An alternative to `offset`.

        page_size : typing.Optional[int]
            Alternative spelling of `limit`. Takes precedence over `limit` when both are sent.

        exclude_id : typing.Optional[str]
            Omit one feature from the results — useful for "related features" lists.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[RoadmapListResponse]
            Roadmap features fetched successfully
        """
        _response = self._client_wrapper.httpx_client.request(
            "api/v1/roadmap",
            method="GET",
            params={
                "status": status,
                "sort": sort,
                "limit": limit,
                "offset": offset,
                "page": page,
                "pageSize": page_size,
                "excludeId": exclude_id,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    RoadmapListResponse,
                    parse_obj_as(
                        type_=RoadmapListResponse,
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

    def get_roadmap_stats(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[RoadmapStatsResponse]:
        """
        Retrieve aggregated roadmap statistics.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[RoadmapStatsResponse]
            Roadmap stats fetched successfully
        """
        _response = self._client_wrapper.httpx_client.request(
            "api/v1/roadmap/stats",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    RoadmapStatsResponse,
                    parse_obj_as(
                        type_=RoadmapStatsResponse,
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

    def get_roadmap_feature_by_id(
        self, id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[RoadmapFeatureResponse]:
        """
        Fetch detailed roadmap feature by ID.

        Parameters
        ----------
        id : str
            Feature ID

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[RoadmapFeatureResponse]
            Feature fetched successfully
        """
        _response = self._client_wrapper.httpx_client.request(
            f"api/v1/roadmap/{encode_path_param(id)}",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    RoadmapFeatureResponse,
                    parse_obj_as(
                        type_=RoadmapFeatureResponse,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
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


class AsyncRawRoadmapClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._client_wrapper = client_wrapper

    async def get_roadmap(
        self,
        *,
        status: typing.Optional[GetRoadmapRequestStatus] = None,
        sort: typing.Optional[GetRoadmapRequestSort] = None,
        limit: typing.Optional[int] = None,
        offset: typing.Optional[int] = None,
        page: typing.Optional[int] = None,
        page_size: typing.Optional[int] = None,
        exclude_id: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[RoadmapListResponse]:
        """
        Fetch roadmap features with optional filtering, sorting, and pagination.

        This endpoint has no user session of its own: call it with an API key holding the
        `roadmap:read` scope, or from a whitelisted first-party origin. A request with neither is
        rejected with `401`.

        Parameters
        ----------
        status : typing.Optional[GetRoadmapRequestStatus]
            Filter features by status

        sort : typing.Optional[GetRoadmapRequestSort]
            Sort order. `recently-completed` orders by completion date (nulls last), then by last
            update.

        limit : typing.Optional[int]
            Items per page. Values above 50 are rejected with `400`.

        offset : typing.Optional[int]
            Number of items to skip. Mutually redundant with `page` — `page` wins if both are sent.

        page : typing.Optional[int]
            1-based page index. An alternative to `offset`.

        page_size : typing.Optional[int]
            Alternative spelling of `limit`. Takes precedence over `limit` when both are sent.

        exclude_id : typing.Optional[str]
            Omit one feature from the results — useful for "related features" lists.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[RoadmapListResponse]
            Roadmap features fetched successfully
        """
        _response = await self._client_wrapper.httpx_client.request(
            "api/v1/roadmap",
            method="GET",
            params={
                "status": status,
                "sort": sort,
                "limit": limit,
                "offset": offset,
                "page": page,
                "pageSize": page_size,
                "excludeId": exclude_id,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    RoadmapListResponse,
                    parse_obj_as(
                        type_=RoadmapListResponse,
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

    async def get_roadmap_stats(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[RoadmapStatsResponse]:
        """
        Retrieve aggregated roadmap statistics.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[RoadmapStatsResponse]
            Roadmap stats fetched successfully
        """
        _response = await self._client_wrapper.httpx_client.request(
            "api/v1/roadmap/stats",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    RoadmapStatsResponse,
                    parse_obj_as(
                        type_=RoadmapStatsResponse,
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

    async def get_roadmap_feature_by_id(
        self, id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[RoadmapFeatureResponse]:
        """
        Fetch detailed roadmap feature by ID.

        Parameters
        ----------
        id : str
            Feature ID

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[RoadmapFeatureResponse]
            Feature fetched successfully
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"api/v1/roadmap/{encode_path_param(id)}",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    RoadmapFeatureResponse,
                    parse_obj_as(
                        type_=RoadmapFeatureResponse,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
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
