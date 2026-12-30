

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
from ..types.delivery_case import DeliveryCase
from ..types.goods_order_detailed import GoodsOrderDetailed
from .types.goods_order_update_items_item import GoodsOrderUpdateItemsItem
from .types.post_goods_orders_id_change_status_request_order_status import (
    PostGoodsOrdersIdChangeStatusRequestOrderStatus,
)
from .types.post_goods_orders_id_code_response import PostGoodsOrdersIdCodeResponse
from .types.post_goods_orders_id_complete_response import PostGoodsOrdersIdCompleteResponse
from pydantic import ValidationError


OMIT = typing.cast(typing.Any, ...)


class RawGoodsOrderClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._client_wrapper = client_wrapper

    def order_detailed_info(
        self, id: int, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[GoodsOrderDetailed]:
        """
        Order detailed info

        Parameters
        ----------
        id : int
            Object ID.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[GoodsOrderDetailed]
            OK.
        """
        _response = self._client_wrapper.httpx_client.request(
            f"goods-orders/{encode_path_param(id)}",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    GoodsOrderDetailed,
                    parse_obj_as(
                        type_=GoodsOrderDetailed,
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

    def change_the_order(
        self,
        id: int,
        *,
        delivery_case: typing.Optional[DeliveryCase] = OMIT,
        items: typing.Optional[typing.Sequence[GoodsOrderUpdateItemsItem]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[GoodsOrderDetailed]:
        """
        Parameters
        ----------
        id : int
            Object ID.

        delivery_case : typing.Optional[DeliveryCase]

        items : typing.Optional[typing.Sequence[GoodsOrderUpdateItemsItem]]
            Items information.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[GoodsOrderDetailed]
            OK
        """
        _response = self._client_wrapper.httpx_client.request(
            f"goods-orders/{encode_path_param(id)}",
            method="PUT",
            json={
                "deliveryCase": convert_and_respect_annotation_metadata(
                    object_=delivery_case, annotation=DeliveryCase, direction="write"
                ),
                "items": convert_and_respect_annotation_metadata(
                    object_=items, annotation=typing.Sequence[GoodsOrderUpdateItemsItem], direction="write"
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
                    GoodsOrderDetailed,
                    parse_obj_as(
                        type_=GoodsOrderDetailed,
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

    def completes_the_order(
        self, id: int, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[PostGoodsOrdersIdCompleteResponse]:
        """
        Completes the order with the ID and creates a transaction.

        Parameters
        ----------
        id : int
            Object ID.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[PostGoodsOrdersIdCompleteResponse]
            OK.
        """
        _response = self._client_wrapper.httpx_client.request(
            f"goods-orders/{encode_path_param(id)}/complete",
            method="POST",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    PostGoodsOrdersIdCompleteResponse,
                    parse_obj_as(
                        type_=PostGoodsOrdersIdCompleteResponse,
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

    def generate_code_to_complete_the_order(
        self, id: int, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[PostGoodsOrdersIdCodeResponse]:
        """
        Generate code to complete the order with the ID

        Parameters
        ----------
        id : int
            Object ID.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[PostGoodsOrdersIdCodeResponse]
            OK.
        """
        _response = self._client_wrapper.httpx_client.request(
            f"goods-orders/{encode_path_param(id)}/code",
            method="POST",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    PostGoodsOrdersIdCodeResponse,
                    parse_obj_as(
                        type_=PostGoodsOrdersIdCodeResponse,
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

    def change_goods_order_processing_status(
        self,
        id: int,
        *,
        order_status: PostGoodsOrdersIdChangeStatusRequestOrderStatus,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[GoodsOrderDetailed]:
        """
        Method to change an goods order processing status

        Parameters
        ----------
        id : int
            Object ID.

        order_status : PostGoodsOrdersIdChangeStatusRequestOrderStatus
            Order processing status.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[GoodsOrderDetailed]
            ОК.
        """
        _response = self._client_wrapper.httpx_client.request(
            f"goods-orders/{encode_path_param(id)}/change-status",
            method="POST",
            json={
                "orderStatus": order_status,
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
                    GoodsOrderDetailed,
                    parse_obj_as(
                        type_=GoodsOrderDetailed,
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

    def cancel_goods_order(
        self, id: int, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[GoodsOrderDetailed]:
        """
        Method to cancel an goods order

        Parameters
        ----------
        id : int
            Object ID.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[GoodsOrderDetailed]
            ОК.
        """
        _response = self._client_wrapper.httpx_client.request(
            f"goods-orders/{encode_path_param(id)}/cancel",
            method="POST",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    GoodsOrderDetailed,
                    parse_obj_as(
                        type_=GoodsOrderDetailed,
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


class AsyncRawGoodsOrderClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._client_wrapper = client_wrapper

    async def order_detailed_info(
        self, id: int, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[GoodsOrderDetailed]:
        """
        Order detailed info

        Parameters
        ----------
        id : int
            Object ID.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[GoodsOrderDetailed]
            OK.
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"goods-orders/{encode_path_param(id)}",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    GoodsOrderDetailed,
                    parse_obj_as(
                        type_=GoodsOrderDetailed,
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

    async def change_the_order(
        self,
        id: int,
        *,
        delivery_case: typing.Optional[DeliveryCase] = OMIT,
        items: typing.Optional[typing.Sequence[GoodsOrderUpdateItemsItem]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[GoodsOrderDetailed]:
        """
        Parameters
        ----------
        id : int
            Object ID.

        delivery_case : typing.Optional[DeliveryCase]

        items : typing.Optional[typing.Sequence[GoodsOrderUpdateItemsItem]]
            Items information.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[GoodsOrderDetailed]
            OK
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"goods-orders/{encode_path_param(id)}",
            method="PUT",
            json={
                "deliveryCase": convert_and_respect_annotation_metadata(
                    object_=delivery_case, annotation=DeliveryCase, direction="write"
                ),
                "items": convert_and_respect_annotation_metadata(
                    object_=items, annotation=typing.Sequence[GoodsOrderUpdateItemsItem], direction="write"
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
                    GoodsOrderDetailed,
                    parse_obj_as(
                        type_=GoodsOrderDetailed,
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

    async def completes_the_order(
        self, id: int, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[PostGoodsOrdersIdCompleteResponse]:
        """
        Completes the order with the ID and creates a transaction.

        Parameters
        ----------
        id : int
            Object ID.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[PostGoodsOrdersIdCompleteResponse]
            OK.
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"goods-orders/{encode_path_param(id)}/complete",
            method="POST",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    PostGoodsOrdersIdCompleteResponse,
                    parse_obj_as(
                        type_=PostGoodsOrdersIdCompleteResponse,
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

    async def generate_code_to_complete_the_order(
        self, id: int, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[PostGoodsOrdersIdCodeResponse]:
        """
        Generate code to complete the order with the ID

        Parameters
        ----------
        id : int
            Object ID.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[PostGoodsOrdersIdCodeResponse]
            OK.
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"goods-orders/{encode_path_param(id)}/code",
            method="POST",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    PostGoodsOrdersIdCodeResponse,
                    parse_obj_as(
                        type_=PostGoodsOrdersIdCodeResponse,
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

    async def change_goods_order_processing_status(
        self,
        id: int,
        *,
        order_status: PostGoodsOrdersIdChangeStatusRequestOrderStatus,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[GoodsOrderDetailed]:
        """
        Method to change an goods order processing status

        Parameters
        ----------
        id : int
            Object ID.

        order_status : PostGoodsOrdersIdChangeStatusRequestOrderStatus
            Order processing status.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[GoodsOrderDetailed]
            ОК.
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"goods-orders/{encode_path_param(id)}/change-status",
            method="POST",
            json={
                "orderStatus": order_status,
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
                    GoodsOrderDetailed,
                    parse_obj_as(
                        type_=GoodsOrderDetailed,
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

    async def cancel_goods_order(
        self, id: int, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[GoodsOrderDetailed]:
        """
        Method to cancel an goods order

        Parameters
        ----------
        id : int
            Object ID.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[GoodsOrderDetailed]
            ОК.
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"goods-orders/{encode_path_param(id)}/cancel",
            method="POST",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    GoodsOrderDetailed,
                    parse_obj_as(
                        type_=GoodsOrderDetailed,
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
