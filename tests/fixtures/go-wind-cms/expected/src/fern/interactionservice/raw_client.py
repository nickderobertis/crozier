

import typing
from json.decoder import JSONDecodeError

from ..core.api_error import ApiError
from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.http_response import AsyncHttpResponse, HttpResponse
from ..core.parse_error import ParsingError
from ..core.pydantic_utilities import parse_obj_as
from ..core.request_options import RequestOptions
from ..types.content_service_v1list_post_response import ContentServiceV1ListPostResponse
from ..types.interaction_service_v1get_counts_response import InteractionServiceV1GetCountsResponse
from ..types.interaction_service_v1get_interaction_status_response import (
    InteractionServiceV1GetInteractionStatusResponse,
)
from ..types.interaction_service_v1like_request_target_type import InteractionServiceV1LikeRequestTargetType
from ..types.interaction_service_v1like_response import InteractionServiceV1LikeResponse
from ..types.interaction_service_v1watch_response import InteractionServiceV1WatchResponse
from .types.interaction_service_list_watched_posts_request_filter_expr_type import (
    InteractionServiceListWatchedPostsRequestFilterExprType,
)
from .types.interaction_service_v1get_counts_request_metrics_item import InteractionServiceV1GetCountsRequestMetricsItem
from .types.interaction_service_v1get_counts_request_target_type import InteractionServiceV1GetCountsRequestTargetType
from .types.interaction_service_v1get_interaction_status_request_target_type import (
    InteractionServiceV1GetInteractionStatusRequestTargetType,
)
from pydantic import ValidationError


OMIT = typing.cast(typing.Any, ...)


class RawInteractionserviceClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._client_wrapper = client_wrapper

    def getcounts(
        self,
        *,
        target_type: typing.Optional[InteractionServiceV1GetCountsRequestTargetType] = OMIT,
        target_ids: typing.Optional[typing.Sequence[int]] = OMIT,
        metrics: typing.Optional[typing.Sequence[InteractionServiceV1GetCountsRequestMetricsItem]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[InteractionServiceV1GetCountsResponse]:
        """
        批量查询计数

        Parameters
        ----------
        target_type : typing.Optional[InteractionServiceV1GetCountsRequestTargetType]

        target_ids : typing.Optional[typing.Sequence[int]]

        metrics : typing.Optional[typing.Sequence[InteractionServiceV1GetCountsRequestMetricsItem]]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[InteractionServiceV1GetCountsResponse]
            OK
        """
        _response = self._client_wrapper.httpx_client.request(
            "app/v1/interactions/counts:list",
            method="POST",
            json={
                "targetType": target_type,
                "targetIds": target_ids,
                "metrics": metrics,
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
                    InteractionServiceV1GetCountsResponse,
                    parse_obj_as(
                        type_=InteractionServiceV1GetCountsResponse,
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

    def like(
        self,
        *,
        target_type: typing.Optional[InteractionServiceV1LikeRequestTargetType] = OMIT,
        target_id: typing.Optional[int] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[InteractionServiceV1LikeResponse]:
        """
        点赞

        Parameters
        ----------
        target_type : typing.Optional[InteractionServiceV1LikeRequestTargetType]

        target_id : typing.Optional[int]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[InteractionServiceV1LikeResponse]
            OK
        """
        _response = self._client_wrapper.httpx_client.request(
            "app/v1/interactions/like",
            method="POST",
            json={
                "targetType": target_type,
                "targetId": target_id,
            },
            request_options=request_options,
            omit=OMIT,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    InteractionServiceV1LikeResponse,
                    parse_obj_as(
                        type_=InteractionServiceV1LikeResponse,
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

    def getinteractionstatus(
        self,
        *,
        target_type: typing.Optional[InteractionServiceV1GetInteractionStatusRequestTargetType] = OMIT,
        target_ids: typing.Optional[typing.Sequence[int]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[InteractionServiceV1GetInteractionStatusResponse]:
        """
        批量查询交互状态

        Parameters
        ----------
        target_type : typing.Optional[InteractionServiceV1GetInteractionStatusRequestTargetType]

        target_ids : typing.Optional[typing.Sequence[int]]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[InteractionServiceV1GetInteractionStatusResponse]
            OK
        """
        _response = self._client_wrapper.httpx_client.request(
            "app/v1/interactions/status",
            method="POST",
            json={
                "targetType": target_type,
                "targetIds": target_ids,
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
                    InteractionServiceV1GetInteractionStatusResponse,
                    parse_obj_as(
                        type_=InteractionServiceV1GetInteractionStatusResponse,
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

    def unlike(
        self,
        *,
        target_type: typing.Optional[InteractionServiceV1LikeRequestTargetType] = OMIT,
        target_id: typing.Optional[int] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[InteractionServiceV1LikeResponse]:
        """
        取消点赞

        Parameters
        ----------
        target_type : typing.Optional[InteractionServiceV1LikeRequestTargetType]

        target_id : typing.Optional[int]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[InteractionServiceV1LikeResponse]
            OK
        """
        _response = self._client_wrapper.httpx_client.request(
            "app/v1/interactions/unlike",
            method="POST",
            json={
                "targetType": target_type,
                "targetId": target_id,
            },
            request_options=request_options,
            omit=OMIT,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    InteractionServiceV1LikeResponse,
                    parse_obj_as(
                        type_=InteractionServiceV1LikeResponse,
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

    def unwatch(
        self, *, post_id: typing.Optional[int] = OMIT, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[InteractionServiceV1WatchResponse]:
        """
        取消收藏 post

        Parameters
        ----------
        post_id : typing.Optional[int]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[InteractionServiceV1WatchResponse]
            OK
        """
        _response = self._client_wrapper.httpx_client.request(
            "app/v1/interactions/unwatch",
            method="POST",
            json={
                "postId": post_id,
            },
            request_options=request_options,
            omit=OMIT,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    InteractionServiceV1WatchResponse,
                    parse_obj_as(
                        type_=InteractionServiceV1WatchResponse,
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

    def watch(
        self, *, post_id: typing.Optional[int] = OMIT, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[InteractionServiceV1WatchResponse]:
        """
        收藏 post

        Parameters
        ----------
        post_id : typing.Optional[int]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[InteractionServiceV1WatchResponse]
            OK
        """
        _response = self._client_wrapper.httpx_client.request(
            "app/v1/interactions/watch",
            method="POST",
            json={
                "postId": post_id,
            },
            request_options=request_options,
            omit=OMIT,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    InteractionServiceV1WatchResponse,
                    parse_obj_as(
                        type_=InteractionServiceV1WatchResponse,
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

    def listwatchedposts(
        self,
        *,
        page: typing.Optional[int] = None,
        page_size: typing.Optional[int] = None,
        offset: typing.Optional[str] = None,
        limit: typing.Optional[int] = None,
        token: typing.Optional[str] = None,
        no_paging: typing.Optional[bool] = None,
        query: typing.Optional[str] = None,
        filter: typing.Optional[str] = None,
        filter_expr_type: typing.Optional[InteractionServiceListWatchedPostsRequestFilterExprType] = None,
        order_by: typing.Optional[str] = None,
        field_mask: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[ContentServiceV1ListPostResponse]:
        """
        列出当前 viewer 收藏的 post

        Parameters
        ----------
        page : typing.Optional[int]
            当前页码（从1开始，默认1）

        page_size : typing.Optional[int]
            每页条数（默认10，建议设置上限如100）

        offset : typing.Optional[str]
            跳过的记录数（从0开始，默认0）

        limit : typing.Optional[int]
            最多返回的记录数（默认10，建议设置上限如100）

        token : typing.Optional[str]
            上一页最后一条记录的游标（如ID/时间戳+ID，首次请求为空）

        no_paging : typing.Optional[bool]
            是否不分页，如果为true，则page和pageSize参数无效。

        query : typing.Optional[str]
            JSON字符串过滤条件，基础语法：{"field1":"val1", "field2___icontains":"val2"}，具体请参见：https://github.com/tx7do/go-crud/tree/main/pagination/filter/README.md

        filter : typing.Optional[str]
            Google AIP规范字符串过滤条件

        filter_expr_type : typing.Optional[InteractionServiceListWatchedPostsRequestFilterExprType]
            过滤表达式类型

        order_by : typing.Optional[str]
            排序条件

        field_mask : typing.Optional[str]
            字段掩码，其作用为SELECT中的字段，其语法为使用逗号分隔字段名，例如：id,realName,userName。如果为空则选中所有字段，即SELECT *。

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[ContentServiceV1ListPostResponse]
            OK
        """
        _response = self._client_wrapper.httpx_client.request(
            "app/v1/interactions/watched-posts",
            method="GET",
            params={
                "page": page,
                "pageSize": page_size,
                "offset": offset,
                "limit": limit,
                "token": token,
                "noPaging": no_paging,
                "query": query,
                "filter": filter,
                "filterExpr.type": filter_expr_type,
                "orderBy": order_by,
                "fieldMask": field_mask,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    ContentServiceV1ListPostResponse,
                    parse_obj_as(
                        type_=ContentServiceV1ListPostResponse,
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


class AsyncRawInteractionserviceClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._client_wrapper = client_wrapper

    async def getcounts(
        self,
        *,
        target_type: typing.Optional[InteractionServiceV1GetCountsRequestTargetType] = OMIT,
        target_ids: typing.Optional[typing.Sequence[int]] = OMIT,
        metrics: typing.Optional[typing.Sequence[InteractionServiceV1GetCountsRequestMetricsItem]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[InteractionServiceV1GetCountsResponse]:
        """
        批量查询计数

        Parameters
        ----------
        target_type : typing.Optional[InteractionServiceV1GetCountsRequestTargetType]

        target_ids : typing.Optional[typing.Sequence[int]]

        metrics : typing.Optional[typing.Sequence[InteractionServiceV1GetCountsRequestMetricsItem]]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[InteractionServiceV1GetCountsResponse]
            OK
        """
        _response = await self._client_wrapper.httpx_client.request(
            "app/v1/interactions/counts:list",
            method="POST",
            json={
                "targetType": target_type,
                "targetIds": target_ids,
                "metrics": metrics,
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
                    InteractionServiceV1GetCountsResponse,
                    parse_obj_as(
                        type_=InteractionServiceV1GetCountsResponse,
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

    async def like(
        self,
        *,
        target_type: typing.Optional[InteractionServiceV1LikeRequestTargetType] = OMIT,
        target_id: typing.Optional[int] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[InteractionServiceV1LikeResponse]:
        """
        点赞

        Parameters
        ----------
        target_type : typing.Optional[InteractionServiceV1LikeRequestTargetType]

        target_id : typing.Optional[int]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[InteractionServiceV1LikeResponse]
            OK
        """
        _response = await self._client_wrapper.httpx_client.request(
            "app/v1/interactions/like",
            method="POST",
            json={
                "targetType": target_type,
                "targetId": target_id,
            },
            request_options=request_options,
            omit=OMIT,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    InteractionServiceV1LikeResponse,
                    parse_obj_as(
                        type_=InteractionServiceV1LikeResponse,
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

    async def getinteractionstatus(
        self,
        *,
        target_type: typing.Optional[InteractionServiceV1GetInteractionStatusRequestTargetType] = OMIT,
        target_ids: typing.Optional[typing.Sequence[int]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[InteractionServiceV1GetInteractionStatusResponse]:
        """
        批量查询交互状态

        Parameters
        ----------
        target_type : typing.Optional[InteractionServiceV1GetInteractionStatusRequestTargetType]

        target_ids : typing.Optional[typing.Sequence[int]]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[InteractionServiceV1GetInteractionStatusResponse]
            OK
        """
        _response = await self._client_wrapper.httpx_client.request(
            "app/v1/interactions/status",
            method="POST",
            json={
                "targetType": target_type,
                "targetIds": target_ids,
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
                    InteractionServiceV1GetInteractionStatusResponse,
                    parse_obj_as(
                        type_=InteractionServiceV1GetInteractionStatusResponse,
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

    async def unlike(
        self,
        *,
        target_type: typing.Optional[InteractionServiceV1LikeRequestTargetType] = OMIT,
        target_id: typing.Optional[int] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[InteractionServiceV1LikeResponse]:
        """
        取消点赞

        Parameters
        ----------
        target_type : typing.Optional[InteractionServiceV1LikeRequestTargetType]

        target_id : typing.Optional[int]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[InteractionServiceV1LikeResponse]
            OK
        """
        _response = await self._client_wrapper.httpx_client.request(
            "app/v1/interactions/unlike",
            method="POST",
            json={
                "targetType": target_type,
                "targetId": target_id,
            },
            request_options=request_options,
            omit=OMIT,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    InteractionServiceV1LikeResponse,
                    parse_obj_as(
                        type_=InteractionServiceV1LikeResponse,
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

    async def unwatch(
        self, *, post_id: typing.Optional[int] = OMIT, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[InteractionServiceV1WatchResponse]:
        """
        取消收藏 post

        Parameters
        ----------
        post_id : typing.Optional[int]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[InteractionServiceV1WatchResponse]
            OK
        """
        _response = await self._client_wrapper.httpx_client.request(
            "app/v1/interactions/unwatch",
            method="POST",
            json={
                "postId": post_id,
            },
            request_options=request_options,
            omit=OMIT,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    InteractionServiceV1WatchResponse,
                    parse_obj_as(
                        type_=InteractionServiceV1WatchResponse,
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

    async def watch(
        self, *, post_id: typing.Optional[int] = OMIT, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[InteractionServiceV1WatchResponse]:
        """
        收藏 post

        Parameters
        ----------
        post_id : typing.Optional[int]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[InteractionServiceV1WatchResponse]
            OK
        """
        _response = await self._client_wrapper.httpx_client.request(
            "app/v1/interactions/watch",
            method="POST",
            json={
                "postId": post_id,
            },
            request_options=request_options,
            omit=OMIT,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    InteractionServiceV1WatchResponse,
                    parse_obj_as(
                        type_=InteractionServiceV1WatchResponse,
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

    async def listwatchedposts(
        self,
        *,
        page: typing.Optional[int] = None,
        page_size: typing.Optional[int] = None,
        offset: typing.Optional[str] = None,
        limit: typing.Optional[int] = None,
        token: typing.Optional[str] = None,
        no_paging: typing.Optional[bool] = None,
        query: typing.Optional[str] = None,
        filter: typing.Optional[str] = None,
        filter_expr_type: typing.Optional[InteractionServiceListWatchedPostsRequestFilterExprType] = None,
        order_by: typing.Optional[str] = None,
        field_mask: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[ContentServiceV1ListPostResponse]:
        """
        列出当前 viewer 收藏的 post

        Parameters
        ----------
        page : typing.Optional[int]
            当前页码（从1开始，默认1）

        page_size : typing.Optional[int]
            每页条数（默认10，建议设置上限如100）

        offset : typing.Optional[str]
            跳过的记录数（从0开始，默认0）

        limit : typing.Optional[int]
            最多返回的记录数（默认10，建议设置上限如100）

        token : typing.Optional[str]
            上一页最后一条记录的游标（如ID/时间戳+ID，首次请求为空）

        no_paging : typing.Optional[bool]
            是否不分页，如果为true，则page和pageSize参数无效。

        query : typing.Optional[str]
            JSON字符串过滤条件，基础语法：{"field1":"val1", "field2___icontains":"val2"}，具体请参见：https://github.com/tx7do/go-crud/tree/main/pagination/filter/README.md

        filter : typing.Optional[str]
            Google AIP规范字符串过滤条件

        filter_expr_type : typing.Optional[InteractionServiceListWatchedPostsRequestFilterExprType]
            过滤表达式类型

        order_by : typing.Optional[str]
            排序条件

        field_mask : typing.Optional[str]
            字段掩码，其作用为SELECT中的字段，其语法为使用逗号分隔字段名，例如：id,realName,userName。如果为空则选中所有字段，即SELECT *。

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[ContentServiceV1ListPostResponse]
            OK
        """
        _response = await self._client_wrapper.httpx_client.request(
            "app/v1/interactions/watched-posts",
            method="GET",
            params={
                "page": page,
                "pageSize": page_size,
                "offset": offset,
                "limit": limit,
                "token": token,
                "noPaging": no_paging,
                "query": query,
                "filter": filter,
                "filterExpr.type": filter_expr_type,
                "orderBy": order_by,
                "fieldMask": field_mask,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    ContentServiceV1ListPostResponse,
                    parse_obj_as(
                        type_=ContentServiceV1ListPostResponse,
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
