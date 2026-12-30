

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.delivery_case import DeliveryCase
from ..types.goods_order_detailed import GoodsOrderDetailed
from .raw_client import AsyncRawGoodsOrderClient, RawGoodsOrderClient
from .types.goods_order_update_items_item import GoodsOrderUpdateItemsItem
from .types.post_goods_orders_id_change_status_request_order_status import (
    PostGoodsOrdersIdChangeStatusRequestOrderStatus,
)
from .types.post_goods_orders_id_code_response import PostGoodsOrdersIdCodeResponse
from .types.post_goods_orders_id_complete_response import PostGoodsOrdersIdCompleteResponse


OMIT = typing.cast(typing.Any, ...)


class GoodsOrderClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawGoodsOrderClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawGoodsOrderClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawGoodsOrderClient
        """
        return self._raw_client

    def order_detailed_info(
        self, id: int, *, request_options: typing.Optional[RequestOptions] = None
    ) -> GoodsOrderDetailed:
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
        GoodsOrderDetailed
            OK.

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            signature="YOUR_SIGNATURE",
            username="YOUR_USERNAME",
            password="YOUR_PASSWORD",
        )
        client.goods_order.order_detailed_info(
            id=1000000,
        )
        """
        _response = self._raw_client.order_detailed_info(id, request_options=request_options)
        return _response.data

    def change_the_order(
        self,
        id: int,
        *,
        delivery_case: typing.Optional[DeliveryCase] = OMIT,
        items: typing.Optional[typing.Sequence[GoodsOrderUpdateItemsItem]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> GoodsOrderDetailed:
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
        GoodsOrderDetailed
            OK

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            signature="YOUR_SIGNATURE",
            username="YOUR_USERNAME",
            password="YOUR_PASSWORD",
        )
        client.goods_order.change_the_order(
            id=1000000,
        )
        """
        _response = self._raw_client.change_the_order(
            id, delivery_case=delivery_case, items=items, request_options=request_options
        )
        return _response.data

    def completes_the_order(
        self, id: int, *, request_options: typing.Optional[RequestOptions] = None
    ) -> PostGoodsOrdersIdCompleteResponse:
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
        PostGoodsOrdersIdCompleteResponse
            OK.

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            signature="YOUR_SIGNATURE",
            username="YOUR_USERNAME",
            password="YOUR_PASSWORD",
        )
        client.goods_order.completes_the_order(
            id=1000000,
        )
        """
        _response = self._raw_client.completes_the_order(id, request_options=request_options)
        return _response.data

    def generate_code_to_complete_the_order(
        self, id: int, *, request_options: typing.Optional[RequestOptions] = None
    ) -> PostGoodsOrdersIdCodeResponse:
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
        PostGoodsOrdersIdCodeResponse
            OK.

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            signature="YOUR_SIGNATURE",
            username="YOUR_USERNAME",
            password="YOUR_PASSWORD",
        )
        client.goods_order.generate_code_to_complete_the_order(
            id=1000000,
        )
        """
        _response = self._raw_client.generate_code_to_complete_the_order(id, request_options=request_options)
        return _response.data

    def change_goods_order_processing_status(
        self,
        id: int,
        *,
        order_status: PostGoodsOrdersIdChangeStatusRequestOrderStatus,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> GoodsOrderDetailed:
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
        GoodsOrderDetailed
            ОК.

        Examples
        --------
        from fern.goods_order import PostGoodsOrdersIdChangeStatusRequestOrderStatus

        from fern import FernApi

        client = FernApi(
            signature="YOUR_SIGNATURE",
            username="YOUR_USERNAME",
            password="YOUR_PASSWORD",
        )
        client.goods_order.change_goods_order_processing_status(
            id=1000000,
            order_status=PostGoodsOrdersIdChangeStatusRequestOrderStatus.WAITING_PAYMENT,
        )
        """
        _response = self._raw_client.change_goods_order_processing_status(
            id, order_status=order_status, request_options=request_options
        )
        return _response.data

    def cancel_goods_order(
        self, id: int, *, request_options: typing.Optional[RequestOptions] = None
    ) -> GoodsOrderDetailed:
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
        GoodsOrderDetailed
            ОК.

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            signature="YOUR_SIGNATURE",
            username="YOUR_USERNAME",
            password="YOUR_PASSWORD",
        )
        client.goods_order.cancel_goods_order(
            id=1000000,
        )
        """
        _response = self._raw_client.cancel_goods_order(id, request_options=request_options)
        return _response.data


class AsyncGoodsOrderClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawGoodsOrderClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawGoodsOrderClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawGoodsOrderClient
        """
        return self._raw_client

    async def order_detailed_info(
        self, id: int, *, request_options: typing.Optional[RequestOptions] = None
    ) -> GoodsOrderDetailed:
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
        GoodsOrderDetailed
            OK.

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            signature="YOUR_SIGNATURE",
            username="YOUR_USERNAME",
            password="YOUR_PASSWORD",
        )


        async def main() -> None:
            await client.goods_order.order_detailed_info(
                id=1000000,
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.order_detailed_info(id, request_options=request_options)
        return _response.data

    async def change_the_order(
        self,
        id: int,
        *,
        delivery_case: typing.Optional[DeliveryCase] = OMIT,
        items: typing.Optional[typing.Sequence[GoodsOrderUpdateItemsItem]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> GoodsOrderDetailed:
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
        GoodsOrderDetailed
            OK

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            signature="YOUR_SIGNATURE",
            username="YOUR_USERNAME",
            password="YOUR_PASSWORD",
        )


        async def main() -> None:
            await client.goods_order.change_the_order(
                id=1000000,
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.change_the_order(
            id, delivery_case=delivery_case, items=items, request_options=request_options
        )
        return _response.data

    async def completes_the_order(
        self, id: int, *, request_options: typing.Optional[RequestOptions] = None
    ) -> PostGoodsOrdersIdCompleteResponse:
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
        PostGoodsOrdersIdCompleteResponse
            OK.

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            signature="YOUR_SIGNATURE",
            username="YOUR_USERNAME",
            password="YOUR_PASSWORD",
        )


        async def main() -> None:
            await client.goods_order.completes_the_order(
                id=1000000,
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.completes_the_order(id, request_options=request_options)
        return _response.data

    async def generate_code_to_complete_the_order(
        self, id: int, *, request_options: typing.Optional[RequestOptions] = None
    ) -> PostGoodsOrdersIdCodeResponse:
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
        PostGoodsOrdersIdCodeResponse
            OK.

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            signature="YOUR_SIGNATURE",
            username="YOUR_USERNAME",
            password="YOUR_PASSWORD",
        )


        async def main() -> None:
            await client.goods_order.generate_code_to_complete_the_order(
                id=1000000,
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.generate_code_to_complete_the_order(id, request_options=request_options)
        return _response.data

    async def change_goods_order_processing_status(
        self,
        id: int,
        *,
        order_status: PostGoodsOrdersIdChangeStatusRequestOrderStatus,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> GoodsOrderDetailed:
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
        GoodsOrderDetailed
            ОК.

        Examples
        --------
        import asyncio

        from fern.goods_order import PostGoodsOrdersIdChangeStatusRequestOrderStatus

        from fern import AsyncFernApi

        client = AsyncFernApi(
            signature="YOUR_SIGNATURE",
            username="YOUR_USERNAME",
            password="YOUR_PASSWORD",
        )


        async def main() -> None:
            await client.goods_order.change_goods_order_processing_status(
                id=1000000,
                order_status=PostGoodsOrdersIdChangeStatusRequestOrderStatus.WAITING_PAYMENT,
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.change_goods_order_processing_status(
            id, order_status=order_status, request_options=request_options
        )
        return _response.data

    async def cancel_goods_order(
        self, id: int, *, request_options: typing.Optional[RequestOptions] = None
    ) -> GoodsOrderDetailed:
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
        GoodsOrderDetailed
            ОК.

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            signature="YOUR_SIGNATURE",
            username="YOUR_USERNAME",
            password="YOUR_PASSWORD",
        )


        async def main() -> None:
            await client.goods_order.cancel_goods_order(
                id=1000000,
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.cancel_goods_order(id, request_options=request_options)
        return _response.data
