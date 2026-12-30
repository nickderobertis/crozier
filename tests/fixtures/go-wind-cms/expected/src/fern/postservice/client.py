

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.content_service_v1list_post_response import ContentServiceV1ListPostResponse
from ..types.content_service_v1post import ContentServiceV1Post
from ..types.content_service_v1post_translation import ContentServiceV1PostTranslation
from ..types.content_service_v1search_posts_response import ContentServiceV1SearchPostsResponse
from .raw_client import AsyncRawPostserviceClient, RawPostserviceClient
from .types.post_service_list_request_filter_expr_type import PostServiceListRequestFilterExprType


OMIT = typing.cast(typing.Any, ...)


class PostserviceClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawPostserviceClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawPostserviceClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawPostserviceClient
        """
        return self._raw_client

    def list(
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
        filter_expr_type: typing.Optional[PostServiceListRequestFilterExprType] = None,
        order_by: typing.Optional[str] = None,
        field_mask: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> ContentServiceV1ListPostResponse:
        """
        获取帖子列表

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

        filter_expr_type : typing.Optional[PostServiceListRequestFilterExprType]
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
        client.postservice.list()
        """
        _response = self._raw_client.list(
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

    def create(
        self,
        *,
        data: typing.Optional[ContentServiceV1Post] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> ContentServiceV1Post:
        """
        创建帖子

        Parameters
        ----------
        data : typing.Optional[ContentServiceV1Post]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ContentServiceV1Post
            OK

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.postservice.create()
        """
        _response = self._raw_client.create(data=data, request_options=request_options)
        return _response.data

    def searchposts(
        self,
        *,
        query: typing.Optional[str] = None,
        language: typing.Optional[str] = None,
        page: typing.Optional[int] = None,
        page_size: typing.Optional[int] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> ContentServiceV1SearchPostsResponse:
        """
        全文搜索帖子（前台，基于 OpenSearch）

         仅返回 PUBLISHED 状态内容；tenant_id 由服务端从登录用户上下文注入，
         客户端无法指定或绕过。故此端点不进鉴权白名单——必须登录后方可搜索。

        Parameters
        ----------
        query : typing.Optional[str]
            搜索查询词

        language : typing.Optional[str]
            语言代码（必填，仅返回该语言的翻译命中）

        page : typing.Optional[int]
            页码（0-based）

        page_size : typing.Optional[int]
            每页条数（服务端封顶 50）

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ContentServiceV1SearchPostsResponse
            OK

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.postservice.searchposts()
        """
        _response = self._raw_client.searchposts(
            query=query, language=language, page=page, page_size=page_size, request_options=request_options
        )
        return _response.data

    def get(
        self,
        id: int,
        *,
        code: typing.Optional[str] = None,
        locale: typing.Optional[str] = None,
        view_mask: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> ContentServiceV1Post:
        """
        获取帖子数据

        Parameters
        ----------
        id : int

        code : typing.Optional[str]

        locale : typing.Optional[str]

        view_mask : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ContentServiceV1Post
            OK

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.postservice.get(
            id=1,
        )
        """
        _response = self._raw_client.get(
            id, code=code, locale=locale, view_mask=view_mask, request_options=request_options
        )
        return _response.data

    def update(
        self,
        id_path_param: int,
        *,
        id: typing.Optional[int] = OMIT,
        data: typing.Optional[ContentServiceV1Post] = OMIT,
        update_mask: typing.Optional[str] = OMIT,
        allow_missing: typing.Optional[bool] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> ContentServiceV1Post:
        """
        更新帖子

        Parameters
        ----------
        id_path_param : int

        id : typing.Optional[int]

        data : typing.Optional[ContentServiceV1Post]

        update_mask : typing.Optional[str]
            要更新的字段列表

        allow_missing : typing.Optional[bool]
            如果设置为true的时候，资源不存在则会新增(插入)，并且在这种情况下`updateMask`字段将会被忽略。

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ContentServiceV1Post
            OK

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.postservice.update(
            id_path_param=1,
        )
        """
        _response = self._raw_client.update(
            id_path_param,
            id=id,
            data=data,
            update_mask=update_mask,
            allow_missing=allow_missing,
            request_options=request_options,
        )
        return _response.data

    def delete(self, id: int, *, request_options: typing.Optional[RequestOptions] = None) -> None:
        """
        删除帖子

        Parameters
        ----------
        id : int

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.postservice.delete(
            id=1,
        )
        """
        _response = self._raw_client.delete(id, request_options=request_options)
        return _response.data

    def gettranslation(
        self,
        id: int,
        *,
        code: typing.Optional[str] = None,
        locale: typing.Optional[str] = None,
        view_mask: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> ContentServiceV1PostTranslation:
        """
        获取翻译数据

        Parameters
        ----------
        id : int

        code : typing.Optional[str]

        locale : typing.Optional[str]

        view_mask : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ContentServiceV1PostTranslation
            OK

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.postservice.gettranslation(
            id=1,
        )
        """
        _response = self._raw_client.gettranslation(
            id, code=code, locale=locale, view_mask=view_mask, request_options=request_options
        )
        return _response.data


class AsyncPostserviceClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawPostserviceClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawPostserviceClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawPostserviceClient
        """
        return self._raw_client

    async def list(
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
        filter_expr_type: typing.Optional[PostServiceListRequestFilterExprType] = None,
        order_by: typing.Optional[str] = None,
        field_mask: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> ContentServiceV1ListPostResponse:
        """
        获取帖子列表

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

        filter_expr_type : typing.Optional[PostServiceListRequestFilterExprType]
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
            await client.postservice.list()


        asyncio.run(main())
        """
        _response = await self._raw_client.list(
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

    async def create(
        self,
        *,
        data: typing.Optional[ContentServiceV1Post] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> ContentServiceV1Post:
        """
        创建帖子

        Parameters
        ----------
        data : typing.Optional[ContentServiceV1Post]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ContentServiceV1Post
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
            await client.postservice.create()


        asyncio.run(main())
        """
        _response = await self._raw_client.create(data=data, request_options=request_options)
        return _response.data

    async def searchposts(
        self,
        *,
        query: typing.Optional[str] = None,
        language: typing.Optional[str] = None,
        page: typing.Optional[int] = None,
        page_size: typing.Optional[int] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> ContentServiceV1SearchPostsResponse:
        """
        全文搜索帖子（前台，基于 OpenSearch）

         仅返回 PUBLISHED 状态内容；tenant_id 由服务端从登录用户上下文注入，
         客户端无法指定或绕过。故此端点不进鉴权白名单——必须登录后方可搜索。

        Parameters
        ----------
        query : typing.Optional[str]
            搜索查询词

        language : typing.Optional[str]
            语言代码（必填，仅返回该语言的翻译命中）

        page : typing.Optional[int]
            页码（0-based）

        page_size : typing.Optional[int]
            每页条数（服务端封顶 50）

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ContentServiceV1SearchPostsResponse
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
            await client.postservice.searchposts()


        asyncio.run(main())
        """
        _response = await self._raw_client.searchposts(
            query=query, language=language, page=page, page_size=page_size, request_options=request_options
        )
        return _response.data

    async def get(
        self,
        id: int,
        *,
        code: typing.Optional[str] = None,
        locale: typing.Optional[str] = None,
        view_mask: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> ContentServiceV1Post:
        """
        获取帖子数据

        Parameters
        ----------
        id : int

        code : typing.Optional[str]

        locale : typing.Optional[str]

        view_mask : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ContentServiceV1Post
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
            await client.postservice.get(
                id=1,
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get(
            id, code=code, locale=locale, view_mask=view_mask, request_options=request_options
        )
        return _response.data

    async def update(
        self,
        id_path_param: int,
        *,
        id: typing.Optional[int] = OMIT,
        data: typing.Optional[ContentServiceV1Post] = OMIT,
        update_mask: typing.Optional[str] = OMIT,
        allow_missing: typing.Optional[bool] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> ContentServiceV1Post:
        """
        更新帖子

        Parameters
        ----------
        id_path_param : int

        id : typing.Optional[int]

        data : typing.Optional[ContentServiceV1Post]

        update_mask : typing.Optional[str]
            要更新的字段列表

        allow_missing : typing.Optional[bool]
            如果设置为true的时候，资源不存在则会新增(插入)，并且在这种情况下`updateMask`字段将会被忽略。

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ContentServiceV1Post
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
            await client.postservice.update(
                id_path_param=1,
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.update(
            id_path_param,
            id=id,
            data=data,
            update_mask=update_mask,
            allow_missing=allow_missing,
            request_options=request_options,
        )
        return _response.data

    async def delete(self, id: int, *, request_options: typing.Optional[RequestOptions] = None) -> None:
        """
        删除帖子

        Parameters
        ----------
        id : int

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.postservice.delete(
                id=1,
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.delete(id, request_options=request_options)
        return _response.data

    async def gettranslation(
        self,
        id: int,
        *,
        code: typing.Optional[str] = None,
        locale: typing.Optional[str] = None,
        view_mask: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> ContentServiceV1PostTranslation:
        """
        获取翻译数据

        Parameters
        ----------
        id : int

        code : typing.Optional[str]

        locale : typing.Optional[str]

        view_mask : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ContentServiceV1PostTranslation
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
            await client.postservice.gettranslation(
                id=1,
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.gettranslation(
            id, code=code, locale=locale, view_mask=view_mask, request_options=request_options
        )
        return _response.data
