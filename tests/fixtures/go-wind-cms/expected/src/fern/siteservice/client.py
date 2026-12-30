

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.site_service_v1list_site_response import SiteServiceV1ListSiteResponse
from ..types.site_service_v1site import SiteServiceV1Site
from .raw_client import AsyncRawSiteserviceClient, RawSiteserviceClient
from .types.site_service_list_request_filter_expr_type import SiteServiceListRequestFilterExprType


OMIT = typing.cast(typing.Any, ...)


class SiteserviceClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawSiteserviceClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawSiteserviceClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawSiteserviceClient
        """
        return self._raw_client

    def getsitebydomain(
        self,
        *,
        domain: typing.Optional[str] = None,
        view_mask: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> SiteServiceV1Site:
        """
        按域名获取当前站点配置（公开：domain 由 BFF 按 Host 填入，调用方不可指定）

        Parameters
        ----------
        domain : typing.Optional[str]

        view_mask : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        SiteServiceV1Site
            OK

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.siteservice.getsitebydomain()
        """
        _response = self._raw_client.getsitebydomain(
            domain=domain, view_mask=view_mask, request_options=request_options
        )
        return _response.data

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
        filter_expr_type: typing.Optional[SiteServiceListRequestFilterExprType] = None,
        order_by: typing.Optional[str] = None,
        field_mask: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> SiteServiceV1ListSiteResponse:
        """
        获取站点列表（公开端点禁用）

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

        filter_expr_type : typing.Optional[SiteServiceListRequestFilterExprType]
            过滤表达式类型

        order_by : typing.Optional[str]
            排序条件

        field_mask : typing.Optional[str]
            字段掩码，其作用为SELECT中的字段，其语法为使用逗号分隔字段名，例如：id,realName,userName。如果为空则选中所有字段，即SELECT *。

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        SiteServiceV1ListSiteResponse
            OK

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.siteservice.list()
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
        data: typing.Optional[SiteServiceV1Site] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> SiteServiceV1Site:
        """
        创建站点（公开端点禁用）

        Parameters
        ----------
        data : typing.Optional[SiteServiceV1Site]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        SiteServiceV1Site
            OK

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.siteservice.create()
        """
        _response = self._raw_client.create(data=data, request_options=request_options)
        return _response.data

    def update(
        self,
        id_path_param: int,
        *,
        id: typing.Optional[int] = OMIT,
        data: typing.Optional[SiteServiceV1Site] = OMIT,
        update_mask: typing.Optional[str] = OMIT,
        allow_missing: typing.Optional[bool] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> SiteServiceV1Site:
        """
        更新站点（公开端点禁用）

        Parameters
        ----------
        id_path_param : int

        id : typing.Optional[int]

        data : typing.Optional[SiteServiceV1Site]

        update_mask : typing.Optional[str]
            要更新的字段列表

        allow_missing : typing.Optional[bool]
            如果设置为true的时候，资源不存在则会新增(插入)，并且在这种情况下`updateMask`字段将会被忽略。

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        SiteServiceV1Site
            OK

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.siteservice.update(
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
        删除站点（公开端点禁用）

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
        client.siteservice.delete(
            id=1,
        )
        """
        _response = self._raw_client.delete(id, request_options=request_options)
        return _response.data


class AsyncSiteserviceClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawSiteserviceClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawSiteserviceClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawSiteserviceClient
        """
        return self._raw_client

    async def getsitebydomain(
        self,
        *,
        domain: typing.Optional[str] = None,
        view_mask: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> SiteServiceV1Site:
        """
        按域名获取当前站点配置（公开：domain 由 BFF 按 Host 填入，调用方不可指定）

        Parameters
        ----------
        domain : typing.Optional[str]

        view_mask : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        SiteServiceV1Site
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
            await client.siteservice.getsitebydomain()


        asyncio.run(main())
        """
        _response = await self._raw_client.getsitebydomain(
            domain=domain, view_mask=view_mask, request_options=request_options
        )
        return _response.data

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
        filter_expr_type: typing.Optional[SiteServiceListRequestFilterExprType] = None,
        order_by: typing.Optional[str] = None,
        field_mask: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> SiteServiceV1ListSiteResponse:
        """
        获取站点列表（公开端点禁用）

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

        filter_expr_type : typing.Optional[SiteServiceListRequestFilterExprType]
            过滤表达式类型

        order_by : typing.Optional[str]
            排序条件

        field_mask : typing.Optional[str]
            字段掩码，其作用为SELECT中的字段，其语法为使用逗号分隔字段名，例如：id,realName,userName。如果为空则选中所有字段，即SELECT *。

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        SiteServiceV1ListSiteResponse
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
            await client.siteservice.list()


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
        data: typing.Optional[SiteServiceV1Site] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> SiteServiceV1Site:
        """
        创建站点（公开端点禁用）

        Parameters
        ----------
        data : typing.Optional[SiteServiceV1Site]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        SiteServiceV1Site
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
            await client.siteservice.create()


        asyncio.run(main())
        """
        _response = await self._raw_client.create(data=data, request_options=request_options)
        return _response.data

    async def update(
        self,
        id_path_param: int,
        *,
        id: typing.Optional[int] = OMIT,
        data: typing.Optional[SiteServiceV1Site] = OMIT,
        update_mask: typing.Optional[str] = OMIT,
        allow_missing: typing.Optional[bool] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> SiteServiceV1Site:
        """
        更新站点（公开端点禁用）

        Parameters
        ----------
        id_path_param : int

        id : typing.Optional[int]

        data : typing.Optional[SiteServiceV1Site]

        update_mask : typing.Optional[str]
            要更新的字段列表

        allow_missing : typing.Optional[bool]
            如果设置为true的时候，资源不存在则会新增(插入)，并且在这种情况下`updateMask`字段将会被忽略。

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        SiteServiceV1Site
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
            await client.siteservice.update(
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
        删除站点（公开端点禁用）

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
            await client.siteservice.delete(
                id=1,
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.delete(id, request_options=request_options)
        return _response.data
