

import typing
from json.decoder import JSONDecodeError

from ..core.api_error import ApiError
from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.http_response import AsyncHttpResponse, HttpResponse
from ..core.jsonable_encoder import encode_path_param
from ..core.parse_error import ParsingError
from ..core.pydantic_utilities import parse_obj_as
from ..core.request_options import RequestOptions
from ..core.serialization import convert_and_respect_annotation_metadata
from ..types.content_service_v1list_post_response import ContentServiceV1ListPostResponse
from ..types.content_service_v1post import ContentServiceV1Post
from ..types.content_service_v1post_translation import ContentServiceV1PostTranslation
from ..types.content_service_v1search_posts_response import ContentServiceV1SearchPostsResponse
from .types.post_service_list_request_filter_expr_type import PostServiceListRequestFilterExprType
from pydantic import ValidationError


OMIT = typing.cast(typing.Any, ...)


class RawPostserviceClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._client_wrapper = client_wrapper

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
    ) -> HttpResponse[ContentServiceV1ListPostResponse]:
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
        HttpResponse[ContentServiceV1ListPostResponse]
            OK
        """
        _response = self._client_wrapper.httpx_client.request(
            "app/v1/posts",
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

    def create(
        self,
        *,
        data: typing.Optional[ContentServiceV1Post] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[ContentServiceV1Post]:
        """
        创建帖子

        Parameters
        ----------
        data : typing.Optional[ContentServiceV1Post]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[ContentServiceV1Post]
            OK
        """
        _response = self._client_wrapper.httpx_client.request(
            "app/v1/posts",
            method="POST",
            json={
                "data": convert_and_respect_annotation_metadata(
                    object_=data, annotation=ContentServiceV1Post, direction="write"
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
                    ContentServiceV1Post,
                    parse_obj_as(
                        type_=ContentServiceV1Post,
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

    def searchposts(
        self,
        *,
        query: typing.Optional[str] = None,
        language: typing.Optional[str] = None,
        page: typing.Optional[int] = None,
        page_size: typing.Optional[int] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[ContentServiceV1SearchPostsResponse]:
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
        HttpResponse[ContentServiceV1SearchPostsResponse]
            OK
        """
        _response = self._client_wrapper.httpx_client.request(
            "app/v1/posts/search",
            method="GET",
            params={
                "query": query,
                "language": language,
                "page": page,
                "pageSize": page_size,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    ContentServiceV1SearchPostsResponse,
                    parse_obj_as(
                        type_=ContentServiceV1SearchPostsResponse,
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

    def get(
        self,
        id: int,
        *,
        code: typing.Optional[str] = None,
        locale: typing.Optional[str] = None,
        view_mask: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[ContentServiceV1Post]:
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
        HttpResponse[ContentServiceV1Post]
            OK
        """
        _response = self._client_wrapper.httpx_client.request(
            f"app/v1/posts/{encode_path_param(id)}",
            method="GET",
            params={
                "code": code,
                "locale": locale,
                "viewMask": view_mask,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    ContentServiceV1Post,
                    parse_obj_as(
                        type_=ContentServiceV1Post,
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

    def update(
        self,
        id_path_param: int,
        *,
        id: typing.Optional[int] = OMIT,
        data: typing.Optional[ContentServiceV1Post] = OMIT,
        update_mask: typing.Optional[str] = OMIT,
        allow_missing: typing.Optional[bool] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[ContentServiceV1Post]:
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
        HttpResponse[ContentServiceV1Post]
            OK
        """
        _response = self._client_wrapper.httpx_client.request(
            f"app/v1/posts/{encode_path_param(id_path_param)}",
            method="PUT",
            json={
                "id": id,
                "data": convert_and_respect_annotation_metadata(
                    object_=data, annotation=ContentServiceV1Post, direction="write"
                ),
                "updateMask": update_mask,
                "allowMissing": allow_missing,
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
                    ContentServiceV1Post,
                    parse_obj_as(
                        type_=ContentServiceV1Post,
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

    def delete(self, id: int, *, request_options: typing.Optional[RequestOptions] = None) -> HttpResponse[None]:
        """
        删除帖子

        Parameters
        ----------
        id : int

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[None]
        """
        _response = self._client_wrapper.httpx_client.request(
            f"app/v1/posts/{encode_path_param(id)}",
            method="DELETE",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                return HttpResponse(response=_response, data=None)
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    def gettranslation(
        self,
        id: int,
        *,
        code: typing.Optional[str] = None,
        locale: typing.Optional[str] = None,
        view_mask: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[ContentServiceV1PostTranslation]:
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
        HttpResponse[ContentServiceV1PostTranslation]
            OK
        """
        _response = self._client_wrapper.httpx_client.request(
            f"app/v1/posts/{encode_path_param(id)}/translation",
            method="GET",
            params={
                "code": code,
                "locale": locale,
                "viewMask": view_mask,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    ContentServiceV1PostTranslation,
                    parse_obj_as(
                        type_=ContentServiceV1PostTranslation,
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


class AsyncRawPostserviceClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._client_wrapper = client_wrapper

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
    ) -> AsyncHttpResponse[ContentServiceV1ListPostResponse]:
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
        AsyncHttpResponse[ContentServiceV1ListPostResponse]
            OK
        """
        _response = await self._client_wrapper.httpx_client.request(
            "app/v1/posts",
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

    async def create(
        self,
        *,
        data: typing.Optional[ContentServiceV1Post] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[ContentServiceV1Post]:
        """
        创建帖子

        Parameters
        ----------
        data : typing.Optional[ContentServiceV1Post]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[ContentServiceV1Post]
            OK
        """
        _response = await self._client_wrapper.httpx_client.request(
            "app/v1/posts",
            method="POST",
            json={
                "data": convert_and_respect_annotation_metadata(
                    object_=data, annotation=ContentServiceV1Post, direction="write"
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
                    ContentServiceV1Post,
                    parse_obj_as(
                        type_=ContentServiceV1Post,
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

    async def searchposts(
        self,
        *,
        query: typing.Optional[str] = None,
        language: typing.Optional[str] = None,
        page: typing.Optional[int] = None,
        page_size: typing.Optional[int] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[ContentServiceV1SearchPostsResponse]:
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
        AsyncHttpResponse[ContentServiceV1SearchPostsResponse]
            OK
        """
        _response = await self._client_wrapper.httpx_client.request(
            "app/v1/posts/search",
            method="GET",
            params={
                "query": query,
                "language": language,
                "page": page,
                "pageSize": page_size,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    ContentServiceV1SearchPostsResponse,
                    parse_obj_as(
                        type_=ContentServiceV1SearchPostsResponse,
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

    async def get(
        self,
        id: int,
        *,
        code: typing.Optional[str] = None,
        locale: typing.Optional[str] = None,
        view_mask: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[ContentServiceV1Post]:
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
        AsyncHttpResponse[ContentServiceV1Post]
            OK
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"app/v1/posts/{encode_path_param(id)}",
            method="GET",
            params={
                "code": code,
                "locale": locale,
                "viewMask": view_mask,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    ContentServiceV1Post,
                    parse_obj_as(
                        type_=ContentServiceV1Post,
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

    async def update(
        self,
        id_path_param: int,
        *,
        id: typing.Optional[int] = OMIT,
        data: typing.Optional[ContentServiceV1Post] = OMIT,
        update_mask: typing.Optional[str] = OMIT,
        allow_missing: typing.Optional[bool] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[ContentServiceV1Post]:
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
        AsyncHttpResponse[ContentServiceV1Post]
            OK
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"app/v1/posts/{encode_path_param(id_path_param)}",
            method="PUT",
            json={
                "id": id,
                "data": convert_and_respect_annotation_metadata(
                    object_=data, annotation=ContentServiceV1Post, direction="write"
                ),
                "updateMask": update_mask,
                "allowMissing": allow_missing,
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
                    ContentServiceV1Post,
                    parse_obj_as(
                        type_=ContentServiceV1Post,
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

    async def delete(
        self, id: int, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[None]:
        """
        删除帖子

        Parameters
        ----------
        id : int

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[None]
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"app/v1/posts/{encode_path_param(id)}",
            method="DELETE",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                return AsyncHttpResponse(response=_response, data=None)
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    async def gettranslation(
        self,
        id: int,
        *,
        code: typing.Optional[str] = None,
        locale: typing.Optional[str] = None,
        view_mask: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[ContentServiceV1PostTranslation]:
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
        AsyncHttpResponse[ContentServiceV1PostTranslation]
            OK
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"app/v1/posts/{encode_path_param(id)}/translation",
            method="GET",
            params={
                "code": code,
                "locale": locale,
                "viewMask": view_mask,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    ContentServiceV1PostTranslation,
                    parse_obj_as(
                        type_=ContentServiceV1PostTranslation,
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
