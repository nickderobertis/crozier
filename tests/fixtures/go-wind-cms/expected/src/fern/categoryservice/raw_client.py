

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
from ..types.content_service_v1category import ContentServiceV1Category
from ..types.content_service_v1category_translation import ContentServiceV1CategoryTranslation
from ..types.content_service_v1list_category_response import ContentServiceV1ListCategoryResponse
from .types.category_service_list_request_filter_expr_type import CategoryServiceListRequestFilterExprType
from pydantic import ValidationError


OMIT = typing.cast(typing.Any, ...)


class RawCategoryserviceClient:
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
        filter_expr_type: typing.Optional[CategoryServiceListRequestFilterExprType] = None,
        order_by: typing.Optional[str] = None,
        field_mask: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[ContentServiceV1ListCategoryResponse]:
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
        HttpResponse[ContentServiceV1ListCategoryResponse]
            OK
        """
        _response = self._client_wrapper.httpx_client.request(
            "app/v1/categories",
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
                    ContentServiceV1ListCategoryResponse,
                    parse_obj_as(
                        type_=ContentServiceV1ListCategoryResponse,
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
        data: typing.Optional[ContentServiceV1Category] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[ContentServiceV1Category]:
        """
        创建类别

        Parameters
        ----------
        data : typing.Optional[ContentServiceV1Category]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[ContentServiceV1Category]
            OK
        """
        _response = self._client_wrapper.httpx_client.request(
            "app/v1/categories",
            method="POST",
            json={
                "data": convert_and_respect_annotation_metadata(
                    object_=data, annotation=ContentServiceV1Category, direction="write"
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
                    ContentServiceV1Category,
                    parse_obj_as(
                        type_=ContentServiceV1Category,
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
    ) -> HttpResponse[ContentServiceV1Category]:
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
        HttpResponse[ContentServiceV1Category]
            OK
        """
        _response = self._client_wrapper.httpx_client.request(
            f"app/v1/categories/{encode_path_param(id)}",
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
                    ContentServiceV1Category,
                    parse_obj_as(
                        type_=ContentServiceV1Category,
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
        data: typing.Optional[ContentServiceV1Category] = OMIT,
        update_mask: typing.Optional[str] = OMIT,
        allow_missing: typing.Optional[bool] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[ContentServiceV1Category]:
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
        HttpResponse[ContentServiceV1Category]
            OK
        """
        _response = self._client_wrapper.httpx_client.request(
            f"app/v1/categories/{encode_path_param(id_path_param)}",
            method="PUT",
            json={
                "id": id,
                "data": convert_and_respect_annotation_metadata(
                    object_=data, annotation=ContentServiceV1Category, direction="write"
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
                    ContentServiceV1Category,
                    parse_obj_as(
                        type_=ContentServiceV1Category,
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
        删除类别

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
            f"app/v1/categories/{encode_path_param(id)}",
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
    ) -> HttpResponse[ContentServiceV1CategoryTranslation]:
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
        HttpResponse[ContentServiceV1CategoryTranslation]
            OK
        """
        _response = self._client_wrapper.httpx_client.request(
            f"app/v1/categories/{encode_path_param(id)}/translation",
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
                    ContentServiceV1CategoryTranslation,
                    parse_obj_as(
                        type_=ContentServiceV1CategoryTranslation,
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


class AsyncRawCategoryserviceClient:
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
        filter_expr_type: typing.Optional[CategoryServiceListRequestFilterExprType] = None,
        order_by: typing.Optional[str] = None,
        field_mask: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[ContentServiceV1ListCategoryResponse]:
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
        AsyncHttpResponse[ContentServiceV1ListCategoryResponse]
            OK
        """
        _response = await self._client_wrapper.httpx_client.request(
            "app/v1/categories",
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
                    ContentServiceV1ListCategoryResponse,
                    parse_obj_as(
                        type_=ContentServiceV1ListCategoryResponse,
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
        data: typing.Optional[ContentServiceV1Category] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[ContentServiceV1Category]:
        """
        创建类别

        Parameters
        ----------
        data : typing.Optional[ContentServiceV1Category]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[ContentServiceV1Category]
            OK
        """
        _response = await self._client_wrapper.httpx_client.request(
            "app/v1/categories",
            method="POST",
            json={
                "data": convert_and_respect_annotation_metadata(
                    object_=data, annotation=ContentServiceV1Category, direction="write"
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
                    ContentServiceV1Category,
                    parse_obj_as(
                        type_=ContentServiceV1Category,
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
    ) -> AsyncHttpResponse[ContentServiceV1Category]:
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
        AsyncHttpResponse[ContentServiceV1Category]
            OK
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"app/v1/categories/{encode_path_param(id)}",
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
                    ContentServiceV1Category,
                    parse_obj_as(
                        type_=ContentServiceV1Category,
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
        data: typing.Optional[ContentServiceV1Category] = OMIT,
        update_mask: typing.Optional[str] = OMIT,
        allow_missing: typing.Optional[bool] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[ContentServiceV1Category]:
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
        AsyncHttpResponse[ContentServiceV1Category]
            OK
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"app/v1/categories/{encode_path_param(id_path_param)}",
            method="PUT",
            json={
                "id": id,
                "data": convert_and_respect_annotation_metadata(
                    object_=data, annotation=ContentServiceV1Category, direction="write"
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
                    ContentServiceV1Category,
                    parse_obj_as(
                        type_=ContentServiceV1Category,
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
        删除类别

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
            f"app/v1/categories/{encode_path_param(id)}",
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
    ) -> AsyncHttpResponse[ContentServiceV1CategoryTranslation]:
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
        AsyncHttpResponse[ContentServiceV1CategoryTranslation]
            OK
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"app/v1/categories/{encode_path_param(id)}/translation",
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
                    ContentServiceV1CategoryTranslation,
                    parse_obj_as(
                        type_=ContentServiceV1CategoryTranslation,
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
