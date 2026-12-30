

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.content_service_v1category import ContentServiceV1Category
from ..types.content_service_v1category_translation import ContentServiceV1CategoryTranslation
from ..types.content_service_v1list_category_response import ContentServiceV1ListCategoryResponse
from .raw_client import AsyncRawCategoryserviceClient, RawCategoryserviceClient
from .types.category_service_list_request_filter_expr_type import CategoryServiceListRequestFilterExprType


OMIT = typing.cast(typing.Any, ...)


class CategoryserviceClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawCategoryserviceClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawCategoryserviceClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawCategoryserviceClient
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
        filter_expr_type: typing.Optional[CategoryServiceListRequestFilterExprType] = None,
        order_by: typing.Optional[str] = None,
        field_mask: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> ContentServiceV1ListCategoryResponse:
        """
        获取类别列表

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

        filter_expr_type : typing.Optional[CategoryServiceListRequestFilterExprType]
            过滤表达式类型

        order_by : typing.Optional[str]
            排序条件

        field_mask : typing.Optional[str]
            字段掩码，其作用为SELECT中的字段，其语法为使用逗号分隔字段名，例如：id,realName,userName。如果为空则选中所有字段，即SELECT *。

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ContentServiceV1ListCategoryResponse
            OK

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.categoryservice.list()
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
        data: typing.Optional[ContentServiceV1Category] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> ContentServiceV1Category:
        """
        创建类别

        Parameters
        ----------
        data : typing.Optional[ContentServiceV1Category]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ContentServiceV1Category
            OK

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.categoryservice.create()
        """
        _response = self._raw_client.create(data=data, request_options=request_options)
        return _response.data

    def get(
        self,
        id: int,
        *,
        code: typing.Optional[str] = None,
        locale: typing.Optional[str] = None,
        view_mask: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> ContentServiceV1Category:
        """
        获取类别数据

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
        ContentServiceV1Category
            OK

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.categoryservice.get(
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
        data: typing.Optional[ContentServiceV1Category] = OMIT,
        update_mask: typing.Optional[str] = OMIT,
        allow_missing: typing.Optional[bool] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> ContentServiceV1Category:
        """
        更新类别

        Parameters
        ----------
        id_path_param : int

        id : typing.Optional[int]

        data : typing.Optional[ContentServiceV1Category]

        update_mask : typing.Optional[str]
            要更新的字段列表

        allow_missing : typing.Optional[bool]
            如果设置为true的时候，资源不存在则会新增(插入)，并且在这种情况下`updateMask`字段将会被忽略。

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ContentServiceV1Category
            OK

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.categoryservice.update(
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
        删除类别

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
        client.categoryservice.delete(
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
    ) -> ContentServiceV1CategoryTranslation:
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
        ContentServiceV1CategoryTranslation
            OK

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.categoryservice.gettranslation(
            id=1,
        )
        """
        _response = self._raw_client.gettranslation(
            id, code=code, locale=locale, view_mask=view_mask, request_options=request_options
        )
        return _response.data


class AsyncCategoryserviceClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawCategoryserviceClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawCategoryserviceClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawCategoryserviceClient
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
        filter_expr_type: typing.Optional[CategoryServiceListRequestFilterExprType] = None,
        order_by: typing.Optional[str] = None,
        field_mask: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> ContentServiceV1ListCategoryResponse:
        """
        获取类别列表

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

        filter_expr_type : typing.Optional[CategoryServiceListRequestFilterExprType]
            过滤表达式类型

        order_by : typing.Optional[str]
            排序条件

        field_mask : typing.Optional[str]
            字段掩码，其作用为SELECT中的字段，其语法为使用逗号分隔字段名，例如：id,realName,userName。如果为空则选中所有字段，即SELECT *。

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ContentServiceV1ListCategoryResponse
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
            await client.categoryservice.list()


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
        data: typing.Optional[ContentServiceV1Category] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> ContentServiceV1Category:
        """
        创建类别

        Parameters
        ----------
        data : typing.Optional[ContentServiceV1Category]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ContentServiceV1Category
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
            await client.categoryservice.create()


        asyncio.run(main())
        """
        _response = await self._raw_client.create(data=data, request_options=request_options)
        return _response.data

    async def get(
        self,
        id: int,
        *,
        code: typing.Optional[str] = None,
        locale: typing.Optional[str] = None,
        view_mask: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> ContentServiceV1Category:
        """
        获取类别数据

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
        ContentServiceV1Category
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
            await client.categoryservice.get(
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
        data: typing.Optional[ContentServiceV1Category] = OMIT,
        update_mask: typing.Optional[str] = OMIT,
        allow_missing: typing.Optional[bool] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> ContentServiceV1Category:
        """
        更新类别

        Parameters
        ----------
        id_path_param : int

        id : typing.Optional[int]

        data : typing.Optional[ContentServiceV1Category]

        update_mask : typing.Optional[str]
            要更新的字段列表

        allow_missing : typing.Optional[bool]
            如果设置为true的时候，资源不存在则会新增(插入)，并且在这种情况下`updateMask`字段将会被忽略。

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ContentServiceV1Category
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
            await client.categoryservice.update(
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
        删除类别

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
            await client.categoryservice.delete(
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
    ) -> ContentServiceV1CategoryTranslation:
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
        ContentServiceV1CategoryTranslation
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
            await client.categoryservice.gettranslation(
                id=1,
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.gettranslation(
            id, code=code, locale=locale, view_mask=view_mask, request_options=request_options
        )
        return _response.data
