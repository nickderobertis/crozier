

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.content_service_v1list_post_response import ContentServiceV1ListPostResponse
from ..types.interaction_service_v1get_counts_response import InteractionServiceV1GetCountsResponse
from ..types.interaction_service_v1get_interaction_status_response import (
    InteractionServiceV1GetInteractionStatusResponse,
)
from ..types.interaction_service_v1like_request_target_type import InteractionServiceV1LikeRequestTargetType
from ..types.interaction_service_v1like_response import InteractionServiceV1LikeResponse
from ..types.interaction_service_v1watch_response import InteractionServiceV1WatchResponse
from .raw_client import AsyncRawInteractionserviceClient, RawInteractionserviceClient
from .types.interaction_service_list_watched_posts_request_filter_expr_type import (
    InteractionServiceListWatchedPostsRequestFilterExprType,
)
from .types.interaction_service_v1get_counts_request_metrics_item import InteractionServiceV1GetCountsRequestMetricsItem
from .types.interaction_service_v1get_counts_request_target_type import InteractionServiceV1GetCountsRequestTargetType
from .types.interaction_service_v1get_interaction_status_request_target_type import (
    InteractionServiceV1GetInteractionStatusRequestTargetType,
)


OMIT = typing.cast(typing.Any, ...)


class InteractionserviceClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawInteractionserviceClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawInteractionserviceClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawInteractionserviceClient
        """
        return self._raw_client

    def getcounts(
        self,
        *,
        target_type: typing.Optional[InteractionServiceV1GetCountsRequestTargetType] = OMIT,
        target_ids: typing.Optional[typing.Sequence[int]] = OMIT,
        metrics: typing.Optional[typing.Sequence[InteractionServiceV1GetCountsRequestMetricsItem]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> InteractionServiceV1GetCountsResponse:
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
        InteractionServiceV1GetCountsResponse
            OK

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.interactionservice.getcounts()
        """
        _response = self._raw_client.getcounts(
            target_type=target_type, target_ids=target_ids, metrics=metrics, request_options=request_options
        )
        return _response.data

    def like(
        self,
        *,
        target_type: typing.Optional[InteractionServiceV1LikeRequestTargetType] = OMIT,
        target_id: typing.Optional[int] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> InteractionServiceV1LikeResponse:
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
        InteractionServiceV1LikeResponse
            OK

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.interactionservice.like()
        """
        _response = self._raw_client.like(target_type=target_type, target_id=target_id, request_options=request_options)
        return _response.data

    def getinteractionstatus(
        self,
        *,
        target_type: typing.Optional[InteractionServiceV1GetInteractionStatusRequestTargetType] = OMIT,
        target_ids: typing.Optional[typing.Sequence[int]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> InteractionServiceV1GetInteractionStatusResponse:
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
        InteractionServiceV1GetInteractionStatusResponse
            OK

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.interactionservice.getinteractionstatus()
        """
        _response = self._raw_client.getinteractionstatus(
            target_type=target_type, target_ids=target_ids, request_options=request_options
        )
        return _response.data

    def unlike(
        self,
        *,
        target_type: typing.Optional[InteractionServiceV1LikeRequestTargetType] = OMIT,
        target_id: typing.Optional[int] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> InteractionServiceV1LikeResponse:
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
        InteractionServiceV1LikeResponse
            OK

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.interactionservice.unlike()
        """
        _response = self._raw_client.unlike(
            target_type=target_type, target_id=target_id, request_options=request_options
        )
        return _response.data

    def unwatch(
        self, *, post_id: typing.Optional[int] = OMIT, request_options: typing.Optional[RequestOptions] = None
    ) -> InteractionServiceV1WatchResponse:
        """
        取消收藏 post

        Parameters
        ----------
        post_id : typing.Optional[int]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        InteractionServiceV1WatchResponse
            OK

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.interactionservice.unwatch()
        """
        _response = self._raw_client.unwatch(post_id=post_id, request_options=request_options)
        return _response.data

    def watch(
        self, *, post_id: typing.Optional[int] = OMIT, request_options: typing.Optional[RequestOptions] = None
    ) -> InteractionServiceV1WatchResponse:
        """
        收藏 post

        Parameters
        ----------
        post_id : typing.Optional[int]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        InteractionServiceV1WatchResponse
            OK

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.interactionservice.watch()
        """
        _response = self._raw_client.watch(post_id=post_id, request_options=request_options)
        return _response.data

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
    ) -> ContentServiceV1ListPostResponse:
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
        ContentServiceV1ListPostResponse
            OK

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.interactionservice.listwatchedposts()
        """
        _response = self._raw_client.listwatchedposts(
            page=page,
            page_size=page_size,
            offset=offset,
            limit=limit,
            token=token,
            no_paging=no_paging,
            query=query,
            filter=filter,
            filter_expr_type=filter_expr_type,
            order_by=order_by,
            field_mask=field_mask,
            request_options=request_options,
        )
        return _response.data


class AsyncInteractionserviceClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawInteractionserviceClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawInteractionserviceClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawInteractionserviceClient
        """
        return self._raw_client

    async def getcounts(
        self,
        *,
        target_type: typing.Optional[InteractionServiceV1GetCountsRequestTargetType] = OMIT,
        target_ids: typing.Optional[typing.Sequence[int]] = OMIT,
        metrics: typing.Optional[typing.Sequence[InteractionServiceV1GetCountsRequestMetricsItem]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> InteractionServiceV1GetCountsResponse:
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
        InteractionServiceV1GetCountsResponse
            OK

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.interactionservice.getcounts()


        asyncio.run(main())
        """
        _response = await self._raw_client.getcounts(
            target_type=target_type, target_ids=target_ids, metrics=metrics, request_options=request_options
        )
        return _response.data

    async def like(
        self,
        *,
        target_type: typing.Optional[InteractionServiceV1LikeRequestTargetType] = OMIT,
        target_id: typing.Optional[int] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> InteractionServiceV1LikeResponse:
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
        InteractionServiceV1LikeResponse
            OK

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.interactionservice.like()


        asyncio.run(main())
        """
        _response = await self._raw_client.like(
            target_type=target_type, target_id=target_id, request_options=request_options
        )
        return _response.data

    async def getinteractionstatus(
        self,
        *,
        target_type: typing.Optional[InteractionServiceV1GetInteractionStatusRequestTargetType] = OMIT,
        target_ids: typing.Optional[typing.Sequence[int]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> InteractionServiceV1GetInteractionStatusResponse:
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
        InteractionServiceV1GetInteractionStatusResponse
            OK

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.interactionservice.getinteractionstatus()


        asyncio.run(main())
        """
        _response = await self._raw_client.getinteractionstatus(
            target_type=target_type, target_ids=target_ids, request_options=request_options
        )
        return _response.data

    async def unlike(
        self,
        *,
        target_type: typing.Optional[InteractionServiceV1LikeRequestTargetType] = OMIT,
        target_id: typing.Optional[int] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> InteractionServiceV1LikeResponse:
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
        InteractionServiceV1LikeResponse
            OK

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.interactionservice.unlike()


        asyncio.run(main())
        """
        _response = await self._raw_client.unlike(
            target_type=target_type, target_id=target_id, request_options=request_options
        )
        return _response.data

    async def unwatch(
        self, *, post_id: typing.Optional[int] = OMIT, request_options: typing.Optional[RequestOptions] = None
    ) -> InteractionServiceV1WatchResponse:
        """
        取消收藏 post

        Parameters
        ----------
        post_id : typing.Optional[int]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        InteractionServiceV1WatchResponse
            OK

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.interactionservice.unwatch()


        asyncio.run(main())
        """
        _response = await self._raw_client.unwatch(post_id=post_id, request_options=request_options)
        return _response.data

    async def watch(
        self, *, post_id: typing.Optional[int] = OMIT, request_options: typing.Optional[RequestOptions] = None
    ) -> InteractionServiceV1WatchResponse:
        """
        收藏 post

        Parameters
        ----------
        post_id : typing.Optional[int]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        InteractionServiceV1WatchResponse
            OK

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.interactionservice.watch()


        asyncio.run(main())
        """
        _response = await self._raw_client.watch(post_id=post_id, request_options=request_options)
        return _response.data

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
    ) -> ContentServiceV1ListPostResponse:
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
        ContentServiceV1ListPostResponse
            OK

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.interactionservice.listwatchedposts()


        asyncio.run(main())
        """
        _response = await self._raw_client.listwatchedposts(
            page=page,
            page_size=page_size,
            offset=offset,
            limit=limit,
            token=token,
            no_paging=no_paging,
            query=query,
            filter=filter,
            filter_expr_type=filter_expr_type,
            order_by=order_by,
            field_mask=field_mask,
            request_options=request_options,
        )
        return _response.data
