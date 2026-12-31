

import datetime as dt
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
from ..types.goods_data import GoodsData
from ..types.goods_detailed import GoodsDetailed
from .types.get_goods_response import GetGoodsResponse
from pydantic import ValidationError


OMIT = typing.cast(typing.Any, ...)


class RawGoodsClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._client_wrapper = client_wrapper

    def list_of_items_categories(
        self,
        *,
        max: typing.Optional[int] = None,
        offset: typing.Optional[int] = None,
        node_id: typing.Optional[int] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[GetGoodsResponse]:
        """
        List of items

        Parameters
        ----------
        max : typing.Optional[int]
            Limit number of results in response.

        offset : typing.Optional[int]
            Rows count to skip.

        node_id : typing.Optional[int]
            Filter items by category ID

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[GetGoodsResponse]
            OK.
        """
        _response = self._client_wrapper.httpx_client.request(
            "goods",
            method="GET",
            params={
                "max": max,
                "offset": offset,
                "nodeId": node_id,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    GetGoodsResponse,
                    parse_obj_as(
                        type_=GetGoodsResponse,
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

    def create_item_category(
        self,
        *,
        name: str,
        data: GoodsData,
        id: typing.Optional[int] = OMIT,
        node_id: typing.Optional[int] = OMIT,
        external_id: typing.Optional[str] = OMIT,
        date_created: typing.Optional[dt.datetime] = OMIT,
        hidden: typing.Optional[bool] = OMIT,
        blocked: typing.Optional[bool] = OMIT,
        image_urls: typing.Optional[typing.Sequence[str]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[GoodsDetailed]:
        """
        Creation of an item or category in UDS. After successful creation, the item will be displayed in the UDS, and the ID of the created category can be used to specify 'nodeId' when creating other items, as well as to get a list of products.

        ### Key aspects
        * The type of the edited object is indicated in the `data.type` field.
        3 values allowed:
        - `CATEGORY` - to create a category;
        - `ITEM` - to create an item;
        - `VARYING_ITEM` - to create an item with options;
        * You can create a subcategory within a category (three levels of nesting are allowed).
        * You can create 20 categories in the main list, 20 subcategories for each category and 20 subcategories for each subcategory.
        * To create an item without category, specify the value `null` in the` nodeId` field.
        * To create an item without quantity limit, send the value `null` in the` inStock` field.

        ### Errors
        |Status|Error code|Description|
        |--- |--- |--- |
        | `400` |badRequest|Validation errors occurred. Refer to the `errors` field for detailed error information.
        | `400` | goods.nodeIndex.invalid| Specification of the identifier `nodeId` to create a category is not allowed|
        | `400` |goods.limitIsReached|Quantity limit exceeded|
        | `401` |unauthorized|API key or company id are incorrect.

        Parameters
        ----------
        name : str
            Goods name.

        data : GoodsData

        id : typing.Optional[int]
            Goods ID in the UDS.

        node_id : typing.Optional[int]
            ID of the category in which the item is included.

        external_id : typing.Optional[str]
            External goods identifier.

        date_created : typing.Optional[dt.datetime]
            Date item created.

        hidden : typing.Optional[bool]
            Is the goods hidden.

        blocked : typing.Optional[bool]
            Is the goods blocked.

        image_urls : typing.Optional[typing.Sequence[str]]
            Array of links to item image.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[GoodsDetailed]
            OK.
        """
        _response = self._client_wrapper.httpx_client.request(
            "goods",
            method="POST",
            json={
                "id": id,
                "name": name,
                "nodeId": node_id,
                "externalId": external_id,
                "dateCreated": date_created,
                "data": convert_and_respect_annotation_metadata(object_=data, annotation=GoodsData, direction="write"),
                "hidden": hidden,
                "blocked": blocked,
                "imageUrls": image_urls,
            },
            request_options=request_options,
            omit=OMIT,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    GoodsDetailed,
                    parse_obj_as(
                        type_=GoodsDetailed,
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

    def get_item_category_information(
        self, id: int, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[GoodsDetailed]:
        """
        Get item/category information by ID.

        Parameters
        ----------
        id : int
            Object ID.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[GoodsDetailed]
            OK.
        """
        _response = self._client_wrapper.httpx_client.request(
            f"goods/{encode_path_param(id)}",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    GoodsDetailed,
                    parse_obj_as(
                        type_=GoodsDetailed,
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

    def update_item_category(
        self,
        id_: int,
        *,
        name: str,
        data: GoodsData,
        id: typing.Optional[int] = OMIT,
        node_id: typing.Optional[int] = OMIT,
        external_id: typing.Optional[str] = OMIT,
        date_created: typing.Optional[dt.datetime] = OMIT,
        hidden: typing.Optional[bool] = OMIT,
        blocked: typing.Optional[bool] = OMIT,
        image_urls: typing.Optional[typing.Sequence[str]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[GoodsDetailed]:
        """
        ### Key aspects
        * The type of the edited object is indicated in the `data.type` field.

        3 values allowed:
        - `CATEGORY` - to create a category;
        - `ITEM` - to create an item;
        - `VARYING_ITEM` - to create an item with options;
        * To move an item to another category, specify the category ID in `nodeId`; n* Moving a category into another category is not allowed;
        * For an item to become uncategorized, specify the value `null` in the` nodeId` field.

        ### Errors
        Status|Error code|Description
        --- |--- |---
         `400` | goods.nodeIndex.invalid| Specification of the identifier `nodeId` to create a category is not allowed
         `400` | goods.limitIsReached|Quantity limit exceeded

        Parameters
        ----------
        id_ : int
            Object ID.

        name : str
            Goods name.

        data : GoodsData

        id : typing.Optional[int]
            Goods ID in the UDS.

        node_id : typing.Optional[int]
            ID of the category in which the item is included.

        external_id : typing.Optional[str]
            External goods identifier.

        date_created : typing.Optional[dt.datetime]
            Date item created.

        hidden : typing.Optional[bool]
            Is the goods hidden.

        blocked : typing.Optional[bool]
            Is the goods blocked.

        image_urls : typing.Optional[typing.Sequence[str]]
            Array of links to item image.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[GoodsDetailed]
            OK.
        """
        _response = self._client_wrapper.httpx_client.request(
            f"goods/{encode_path_param(id_)}",
            method="PUT",
            json={
                "id": id,
                "name": name,
                "nodeId": node_id,
                "externalId": external_id,
                "dateCreated": date_created,
                "data": convert_and_respect_annotation_metadata(object_=data, annotation=GoodsData, direction="write"),
                "hidden": hidden,
                "blocked": blocked,
                "imageUrls": image_urls,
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
                    GoodsDetailed,
                    parse_obj_as(
                        type_=GoodsDetailed,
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

    def delete_item_category(
        self, id: int, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[None]:
        """
        Delete item/category by its ID

        Parameters
        ----------
        id : int
            Object ID.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[None]
        """
        _response = self._client_wrapper.httpx_client.request(
            f"goods/{encode_path_param(id)}",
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

    def get_item_category_information_by_external_identifier(
        self, external_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[GoodsDetailed]:
        """
        Get item/category information by external identifier.

        Parameters
        ----------
        external_id : str
            Object external identifier.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[GoodsDetailed]
            OK.
        """
        _response = self._client_wrapper.httpx_client.request(
            f"goods/external/{encode_path_param(external_id)}",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    GoodsDetailed,
                    parse_obj_as(
                        type_=GoodsDetailed,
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

    def update_item_category_by_external_identifier(
        self,
        external_id_: str,
        *,
        name: str,
        data: GoodsData,
        id: typing.Optional[int] = OMIT,
        node_id: typing.Optional[int] = OMIT,
        external_id: typing.Optional[str] = OMIT,
        date_created: typing.Optional[dt.datetime] = OMIT,
        hidden: typing.Optional[bool] = OMIT,
        blocked: typing.Optional[bool] = OMIT,
        image_urls: typing.Optional[typing.Sequence[str]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[GoodsDetailed]:
        """
        ### Key aspects
        * The type of the edited object is indicated in the `data.type` field.

        3 values allowed:
        - `CATEGORY` - to create a category;
        - `ITEM` - to create an item;
        - `VARYING_ITEM` - to create an item with options;
        * To move an item to another category, specify the category ID in `nodeId`;
        * For an item to become uncategorized, specify the value `null` in the` nodeId` field.

        ### Errors
        Status|Error code|Description
        --- |--- |---
         `400` | goods.nodeIndex.invalid| Specification of the identifier `nodeId` to create a category is not allowed
         `404` | notFound| Item with this external identifier not found

        Parameters
        ----------
        external_id_ : str
            Object external identifier.

        name : str
            Goods name.

        data : GoodsData

        id : typing.Optional[int]
            Goods ID in the UDS.

        node_id : typing.Optional[int]
            ID of the category in which the item is included.

        external_id : typing.Optional[str]
            External goods identifier.

        date_created : typing.Optional[dt.datetime]
            Date item created.

        hidden : typing.Optional[bool]
            Is the goods hidden.

        blocked : typing.Optional[bool]
            Is the goods blocked.

        image_urls : typing.Optional[typing.Sequence[str]]
            Array of links to item image.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[GoodsDetailed]
            OK.
        """
        _response = self._client_wrapper.httpx_client.request(
            f"goods/external/{encode_path_param(external_id_)}",
            method="PUT",
            json={
                "id": id,
                "name": name,
                "nodeId": node_id,
                "externalId": external_id,
                "dateCreated": date_created,
                "data": convert_and_respect_annotation_metadata(object_=data, annotation=GoodsData, direction="write"),
                "hidden": hidden,
                "blocked": blocked,
                "imageUrls": image_urls,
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
                    GoodsDetailed,
                    parse_obj_as(
                        type_=GoodsDetailed,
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

    def delete_item_category_by_external_identifier(
        self, external_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[None]:
        """
        Delete item/category by external identifier.

        Parameters
        ----------
        external_id : str
            Object external identifier.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[None]
        """
        _response = self._client_wrapper.httpx_client.request(
            f"goods/external/{encode_path_param(external_id)}",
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


class AsyncRawGoodsClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._client_wrapper = client_wrapper

    async def list_of_items_categories(
        self,
        *,
        max: typing.Optional[int] = None,
        offset: typing.Optional[int] = None,
        node_id: typing.Optional[int] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[GetGoodsResponse]:
        """
        List of items

        Parameters
        ----------
        max : typing.Optional[int]
            Limit number of results in response.

        offset : typing.Optional[int]
            Rows count to skip.

        node_id : typing.Optional[int]
            Filter items by category ID

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[GetGoodsResponse]
            OK.
        """
        _response = await self._client_wrapper.httpx_client.request(
            "goods",
            method="GET",
            params={
                "max": max,
                "offset": offset,
                "nodeId": node_id,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    GetGoodsResponse,
                    parse_obj_as(
                        type_=GetGoodsResponse,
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

    async def create_item_category(
        self,
        *,
        name: str,
        data: GoodsData,
        id: typing.Optional[int] = OMIT,
        node_id: typing.Optional[int] = OMIT,
        external_id: typing.Optional[str] = OMIT,
        date_created: typing.Optional[dt.datetime] = OMIT,
        hidden: typing.Optional[bool] = OMIT,
        blocked: typing.Optional[bool] = OMIT,
        image_urls: typing.Optional[typing.Sequence[str]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[GoodsDetailed]:
        """
        Creation of an item or category in UDS. After successful creation, the item will be displayed in the UDS, and the ID of the created category can be used to specify 'nodeId' when creating other items, as well as to get a list of products.

        ### Key aspects
        * The type of the edited object is indicated in the `data.type` field.
        3 values allowed:
        - `CATEGORY` - to create a category;
        - `ITEM` - to create an item;
        - `VARYING_ITEM` - to create an item with options;
        * You can create a subcategory within a category (three levels of nesting are allowed).
        * You can create 20 categories in the main list, 20 subcategories for each category and 20 subcategories for each subcategory.
        * To create an item without category, specify the value `null` in the` nodeId` field.
        * To create an item without quantity limit, send the value `null` in the` inStock` field.

        ### Errors
        |Status|Error code|Description|
        |--- |--- |--- |
        | `400` |badRequest|Validation errors occurred. Refer to the `errors` field for detailed error information.
        | `400` | goods.nodeIndex.invalid| Specification of the identifier `nodeId` to create a category is not allowed|
        | `400` |goods.limitIsReached|Quantity limit exceeded|
        | `401` |unauthorized|API key or company id are incorrect.

        Parameters
        ----------
        name : str
            Goods name.

        data : GoodsData

        id : typing.Optional[int]
            Goods ID in the UDS.

        node_id : typing.Optional[int]
            ID of the category in which the item is included.

        external_id : typing.Optional[str]
            External goods identifier.

        date_created : typing.Optional[dt.datetime]
            Date item created.

        hidden : typing.Optional[bool]
            Is the goods hidden.

        blocked : typing.Optional[bool]
            Is the goods blocked.

        image_urls : typing.Optional[typing.Sequence[str]]
            Array of links to item image.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[GoodsDetailed]
            OK.
        """
        _response = await self._client_wrapper.httpx_client.request(
            "goods",
            method="POST",
            json={
                "id": id,
                "name": name,
                "nodeId": node_id,
                "externalId": external_id,
                "dateCreated": date_created,
                "data": convert_and_respect_annotation_metadata(object_=data, annotation=GoodsData, direction="write"),
                "hidden": hidden,
                "blocked": blocked,
                "imageUrls": image_urls,
            },
            request_options=request_options,
            omit=OMIT,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    GoodsDetailed,
                    parse_obj_as(
                        type_=GoodsDetailed,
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

    async def get_item_category_information(
        self, id: int, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[GoodsDetailed]:
        """
        Get item/category information by ID.

        Parameters
        ----------
        id : int
            Object ID.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[GoodsDetailed]
            OK.
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"goods/{encode_path_param(id)}",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    GoodsDetailed,
                    parse_obj_as(
                        type_=GoodsDetailed,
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

    async def update_item_category(
        self,
        id_: int,
        *,
        name: str,
        data: GoodsData,
        id: typing.Optional[int] = OMIT,
        node_id: typing.Optional[int] = OMIT,
        external_id: typing.Optional[str] = OMIT,
        date_created: typing.Optional[dt.datetime] = OMIT,
        hidden: typing.Optional[bool] = OMIT,
        blocked: typing.Optional[bool] = OMIT,
        image_urls: typing.Optional[typing.Sequence[str]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[GoodsDetailed]:
        """
        ### Key aspects
        * The type of the edited object is indicated in the `data.type` field.

        3 values allowed:
        - `CATEGORY` - to create a category;
        - `ITEM` - to create an item;
        - `VARYING_ITEM` - to create an item with options;
        * To move an item to another category, specify the category ID in `nodeId`; n* Moving a category into another category is not allowed;
        * For an item to become uncategorized, specify the value `null` in the` nodeId` field.

        ### Errors
        Status|Error code|Description
        --- |--- |---
         `400` | goods.nodeIndex.invalid| Specification of the identifier `nodeId` to create a category is not allowed
         `400` | goods.limitIsReached|Quantity limit exceeded

        Parameters
        ----------
        id_ : int
            Object ID.

        name : str
            Goods name.

        data : GoodsData

        id : typing.Optional[int]
            Goods ID in the UDS.

        node_id : typing.Optional[int]
            ID of the category in which the item is included.

        external_id : typing.Optional[str]
            External goods identifier.

        date_created : typing.Optional[dt.datetime]
            Date item created.

        hidden : typing.Optional[bool]
            Is the goods hidden.

        blocked : typing.Optional[bool]
            Is the goods blocked.

        image_urls : typing.Optional[typing.Sequence[str]]
            Array of links to item image.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[GoodsDetailed]
            OK.
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"goods/{encode_path_param(id_)}",
            method="PUT",
            json={
                "id": id,
                "name": name,
                "nodeId": node_id,
                "externalId": external_id,
                "dateCreated": date_created,
                "data": convert_and_respect_annotation_metadata(object_=data, annotation=GoodsData, direction="write"),
                "hidden": hidden,
                "blocked": blocked,
                "imageUrls": image_urls,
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
                    GoodsDetailed,
                    parse_obj_as(
                        type_=GoodsDetailed,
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

    async def delete_item_category(
        self, id: int, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[None]:
        """
        Delete item/category by its ID

        Parameters
        ----------
        id : int
            Object ID.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[None]
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"goods/{encode_path_param(id)}",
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

    async def get_item_category_information_by_external_identifier(
        self, external_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[GoodsDetailed]:
        """
        Get item/category information by external identifier.

        Parameters
        ----------
        external_id : str
            Object external identifier.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[GoodsDetailed]
            OK.
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"goods/external/{encode_path_param(external_id)}",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    GoodsDetailed,
                    parse_obj_as(
                        type_=GoodsDetailed,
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

    async def update_item_category_by_external_identifier(
        self,
        external_id_: str,
        *,
        name: str,
        data: GoodsData,
        id: typing.Optional[int] = OMIT,
        node_id: typing.Optional[int] = OMIT,
        external_id: typing.Optional[str] = OMIT,
        date_created: typing.Optional[dt.datetime] = OMIT,
        hidden: typing.Optional[bool] = OMIT,
        blocked: typing.Optional[bool] = OMIT,
        image_urls: typing.Optional[typing.Sequence[str]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[GoodsDetailed]:
        """
        ### Key aspects
        * The type of the edited object is indicated in the `data.type` field.

        3 values allowed:
        - `CATEGORY` - to create a category;
        - `ITEM` - to create an item;
        - `VARYING_ITEM` - to create an item with options;
        * To move an item to another category, specify the category ID in `nodeId`;
        * For an item to become uncategorized, specify the value `null` in the` nodeId` field.

        ### Errors
        Status|Error code|Description
        --- |--- |---
         `400` | goods.nodeIndex.invalid| Specification of the identifier `nodeId` to create a category is not allowed
         `404` | notFound| Item with this external identifier not found

        Parameters
        ----------
        external_id_ : str
            Object external identifier.

        name : str
            Goods name.

        data : GoodsData

        id : typing.Optional[int]
            Goods ID in the UDS.

        node_id : typing.Optional[int]
            ID of the category in which the item is included.

        external_id : typing.Optional[str]
            External goods identifier.

        date_created : typing.Optional[dt.datetime]
            Date item created.

        hidden : typing.Optional[bool]
            Is the goods hidden.

        blocked : typing.Optional[bool]
            Is the goods blocked.

        image_urls : typing.Optional[typing.Sequence[str]]
            Array of links to item image.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[GoodsDetailed]
            OK.
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"goods/external/{encode_path_param(external_id_)}",
            method="PUT",
            json={
                "id": id,
                "name": name,
                "nodeId": node_id,
                "externalId": external_id,
                "dateCreated": date_created,
                "data": convert_and_respect_annotation_metadata(object_=data, annotation=GoodsData, direction="write"),
                "hidden": hidden,
                "blocked": blocked,
                "imageUrls": image_urls,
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
                    GoodsDetailed,
                    parse_obj_as(
                        type_=GoodsDetailed,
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

    async def delete_item_category_by_external_identifier(
        self, external_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[None]:
        """
        Delete item/category by external identifier.

        Parameters
        ----------
        external_id : str
            Object external identifier.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[None]
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"goods/external/{encode_path_param(external_id)}",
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
