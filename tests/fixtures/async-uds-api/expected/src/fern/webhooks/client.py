

import datetime as dt
import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.customer_short_info import CustomerShortInfo
from ..types.delivery_type import DeliveryType
from ..types.goods_order_item import GoodsOrderItem
from ..types.goods_order_state import GoodsOrderState
from ..types.goods_order_update_status import GoodsOrderUpdateStatus
from ..types.membership_tier import MembershipTier
from ..types.online_payment import OnlinePayment
from ..types.operation import Operation
from ..types.payment_method import PaymentMethod
from ..types.purchase_calc import PurchaseCalc
from .raw_client import AsyncRawWebhooksClient, RawWebhooksClient


OMIT = typing.cast(typing.Any, ...)


class WebhooksClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawWebhooksClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawWebhooksClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawWebhooksClient
        """
        return self._raw_client

    def transaction_created(
        self,
        *,
        origin_request_id: str,
        timestamp: dt.datetime,
        request: Operation,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Parameters
        ----------
        origin_request_id : str
            Query identifier (UUID).

        timestamp : dt.datetime
            Timestamp in ISO8601 date format.

        request : Operation

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        import datetime

        from fern import FernApi, Operation_Purchase

        client = FernApi(
            signature="YOUR_SIGNATURE",
            username="YOUR_USERNAME",
            password="YOUR_PASSWORD",
        )
        client.webhooks.transaction_created(
            origin_request_id="X-Origin-Request-Id",
            timestamp=datetime.datetime.fromisoformat(
                "2024-01-15 09:30:00+00:00",
            ),
            request=Operation_Purchase(),
        )
        """
        _response = self._raw_client.transaction_created(
            origin_request_id=origin_request_id, timestamp=timestamp, request=request, request_options=request_options
        )
        return _response.data

    def new_customer(
        self,
        *,
        origin_request_id: str,
        timestamp: dt.datetime,
        id: typing.Optional[int] = OMIT,
        inviter_id: typing.Optional[int] = OMIT,
        points: typing.Optional[float] = OMIT,
        discount_rate: typing.Optional[float] = OMIT,
        cashback_rate: typing.Optional[float] = OMIT,
        cash_spent: typing.Optional[float] = OMIT,
        saved_funds: typing.Optional[float] = OMIT,
        invited_count: typing.Optional[int] = OMIT,
        effective_invited_count: typing.Optional[int] = OMIT,
        operations_count: typing.Optional[int] = OMIT,
        full_refunds_count: typing.Optional[int] = OMIT,
        note: typing.Optional[str] = OMIT,
        membership_tier: typing.Optional[MembershipTier] = OMIT,
        date_created: typing.Optional[dt.datetime] = OMIT,
        last_transaction_time: typing.Optional[dt.datetime] = OMIT,
        points_expire_in: typing.Optional[dt.datetime] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Parameters
        ----------
        origin_request_id : str
            Query identifier (UUID).

        timestamp : dt.datetime
            Timestamp in ISO8601 date format.

        id : typing.Optional[int]
            Customer ID in the company.

        inviter_id : typing.Optional[int]
            ID of the inviting user in the company.

        points : typing.Optional[float]
            Points available.

        discount_rate : typing.Optional[float]
            Discount rate (as a percentage).

        cashback_rate : typing.Optional[float]
            Cashback rate (as a percentage) for this UDS user.

        cash_spent : typing.Optional[float]
            Sum of paid with cash.

        saved_funds : typing.Optional[float]
            Sum of discount and sum of paid with points, certificates.

        invited_count : typing.Optional[int]
            Number of recommendations.

        effective_invited_count : typing.Optional[int]
            Number of effective recommendations.

        operations_count : typing.Optional[int]
            Number of purchases.

        full_refunds_count : typing.Optional[int]
            Number of full refunds.

        note : typing.Optional[str]
            Note.

        membership_tier : typing.Optional[MembershipTier]

        date_created : typing.Optional[dt.datetime]
            Date when the customer joined the company.

        last_transaction_time : typing.Optional[dt.datetime]
            Date and time when the customer made the last transaction.

        points_expire_in : typing.Optional[dt.datetime]
            Date and time when the customer's points will be expired.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        import datetime

        from fern import FernApi

        client = FernApi(
            signature="YOUR_SIGNATURE",
            username="YOUR_USERNAME",
            password="YOUR_PASSWORD",
        )
        client.webhooks.new_customer(
            origin_request_id="X-Origin-Request-Id",
            timestamp=datetime.datetime.fromisoformat(
                "2024-01-15 09:30:00+00:00",
            ),
        )
        """
        _response = self._raw_client.new_customer(
            origin_request_id=origin_request_id,
            timestamp=timestamp,
            id=id,
            inviter_id=inviter_id,
            points=points,
            discount_rate=discount_rate,
            cashback_rate=cashback_rate,
            cash_spent=cash_spent,
            saved_funds=saved_funds,
            invited_count=invited_count,
            effective_invited_count=effective_invited_count,
            operations_count=operations_count,
            full_refunds_count=full_refunds_count,
            note=note,
            membership_tier=membership_tier,
            date_created=date_created,
            last_transaction_time=last_transaction_time,
            points_expire_in=points_expire_in,
            request_options=request_options,
        )
        return _response.data

    def new_order(
        self,
        *,
        origin_request_id: str,
        timestamp: dt.datetime,
        id: typing.Optional[int] = OMIT,
        date_created: typing.Optional[dt.datetime] = OMIT,
        comment: typing.Optional[str] = OMIT,
        state: typing.Optional[GoodsOrderState] = OMIT,
        order_status: typing.Optional[GoodsOrderUpdateStatus] = OMIT,
        cash: typing.Optional[float] = OMIT,
        points: typing.Optional[float] = OMIT,
        total: typing.Optional[float] = OMIT,
        certificate_points: typing.Optional[float] = OMIT,
        customer: typing.Optional[CustomerShortInfo] = OMIT,
        delivery: typing.Optional[DeliveryType] = OMIT,
        online_payment: typing.Optional[OnlinePayment] = OMIT,
        payment_method: typing.Optional[PaymentMethod] = OMIT,
        items: typing.Optional[typing.Sequence[GoodsOrderItem]] = OMIT,
        purchase: typing.Optional[PurchaseCalc] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Parameters
        ----------
        origin_request_id : str
            Query identifier (UUID).

        timestamp : dt.datetime
            Timestamp in ISO8601 date format.

        id : typing.Optional[int]
            Order ID in the UDS.

        date_created : typing.Optional[dt.datetime]
            Order date.

        comment : typing.Optional[str]
            Comment on the order.

        state : typing.Optional[GoodsOrderState]
            Order status.

        order_status : typing.Optional[GoodsOrderUpdateStatus]
            Order processing status.

        cash : typing.Optional[float]
            Amount payable in currency units.

        points : typing.Optional[float]
            Number of deducted points.

        total : typing.Optional[float]
            Total order amount.

        certificate_points : typing.Optional[float]
            Number of deducted certificate points.

        customer : typing.Optional[CustomerShortInfo]

        delivery : typing.Optional[DeliveryType]

        online_payment : typing.Optional[OnlinePayment]

        payment_method : typing.Optional[PaymentMethod]

        items : typing.Optional[typing.Sequence[GoodsOrderItem]]
            Items information.

        purchase : typing.Optional[PurchaseCalc]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        import datetime

        from fern import FernApi

        client = FernApi(
            signature="YOUR_SIGNATURE",
            username="YOUR_USERNAME",
            password="YOUR_PASSWORD",
        )
        client.webhooks.new_order(
            origin_request_id="X-Origin-Request-Id",
            timestamp=datetime.datetime.fromisoformat(
                "2024-01-15 09:30:00+00:00",
            ),
        )
        """
        _response = self._raw_client.new_order(
            origin_request_id=origin_request_id,
            timestamp=timestamp,
            id=id,
            date_created=date_created,
            comment=comment,
            state=state,
            order_status=order_status,
            cash=cash,
            points=points,
            total=total,
            certificate_points=certificate_points,
            customer=customer,
            delivery=delivery,
            online_payment=online_payment,
            payment_method=payment_method,
            items=items,
            purchase=purchase,
            request_options=request_options,
        )
        return _response.data


class AsyncWebhooksClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawWebhooksClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawWebhooksClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawWebhooksClient
        """
        return self._raw_client

    async def transaction_created(
        self,
        *,
        origin_request_id: str,
        timestamp: dt.datetime,
        request: Operation,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Parameters
        ----------
        origin_request_id : str
            Query identifier (UUID).

        timestamp : dt.datetime
            Timestamp in ISO8601 date format.

        request : Operation

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        import asyncio
        import datetime

        from fern import AsyncFernApi, Operation_Purchase

        client = AsyncFernApi(
            signature="YOUR_SIGNATURE",
            username="YOUR_USERNAME",
            password="YOUR_PASSWORD",
        )


        async def main() -> None:
            await client.webhooks.transaction_created(
                origin_request_id="X-Origin-Request-Id",
                timestamp=datetime.datetime.fromisoformat(
                    "2024-01-15 09:30:00+00:00",
                ),
                request=Operation_Purchase(),
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.transaction_created(
            origin_request_id=origin_request_id, timestamp=timestamp, request=request, request_options=request_options
        )
        return _response.data

    async def new_customer(
        self,
        *,
        origin_request_id: str,
        timestamp: dt.datetime,
        id: typing.Optional[int] = OMIT,
        inviter_id: typing.Optional[int] = OMIT,
        points: typing.Optional[float] = OMIT,
        discount_rate: typing.Optional[float] = OMIT,
        cashback_rate: typing.Optional[float] = OMIT,
        cash_spent: typing.Optional[float] = OMIT,
        saved_funds: typing.Optional[float] = OMIT,
        invited_count: typing.Optional[int] = OMIT,
        effective_invited_count: typing.Optional[int] = OMIT,
        operations_count: typing.Optional[int] = OMIT,
        full_refunds_count: typing.Optional[int] = OMIT,
        note: typing.Optional[str] = OMIT,
        membership_tier: typing.Optional[MembershipTier] = OMIT,
        date_created: typing.Optional[dt.datetime] = OMIT,
        last_transaction_time: typing.Optional[dt.datetime] = OMIT,
        points_expire_in: typing.Optional[dt.datetime] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Parameters
        ----------
        origin_request_id : str
            Query identifier (UUID).

        timestamp : dt.datetime
            Timestamp in ISO8601 date format.

        id : typing.Optional[int]
            Customer ID in the company.

        inviter_id : typing.Optional[int]
            ID of the inviting user in the company.

        points : typing.Optional[float]
            Points available.

        discount_rate : typing.Optional[float]
            Discount rate (as a percentage).

        cashback_rate : typing.Optional[float]
            Cashback rate (as a percentage) for this UDS user.

        cash_spent : typing.Optional[float]
            Sum of paid with cash.

        saved_funds : typing.Optional[float]
            Sum of discount and sum of paid with points, certificates.

        invited_count : typing.Optional[int]
            Number of recommendations.

        effective_invited_count : typing.Optional[int]
            Number of effective recommendations.

        operations_count : typing.Optional[int]
            Number of purchases.

        full_refunds_count : typing.Optional[int]
            Number of full refunds.

        note : typing.Optional[str]
            Note.

        membership_tier : typing.Optional[MembershipTier]

        date_created : typing.Optional[dt.datetime]
            Date when the customer joined the company.

        last_transaction_time : typing.Optional[dt.datetime]
            Date and time when the customer made the last transaction.

        points_expire_in : typing.Optional[dt.datetime]
            Date and time when the customer's points will be expired.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        import asyncio
        import datetime

        from fern import AsyncFernApi

        client = AsyncFernApi(
            signature="YOUR_SIGNATURE",
            username="YOUR_USERNAME",
            password="YOUR_PASSWORD",
        )


        async def main() -> None:
            await client.webhooks.new_customer(
                origin_request_id="X-Origin-Request-Id",
                timestamp=datetime.datetime.fromisoformat(
                    "2024-01-15 09:30:00+00:00",
                ),
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.new_customer(
            origin_request_id=origin_request_id,
            timestamp=timestamp,
            id=id,
            inviter_id=inviter_id,
            points=points,
            discount_rate=discount_rate,
            cashback_rate=cashback_rate,
            cash_spent=cash_spent,
            saved_funds=saved_funds,
            invited_count=invited_count,
            effective_invited_count=effective_invited_count,
            operations_count=operations_count,
            full_refunds_count=full_refunds_count,
            note=note,
            membership_tier=membership_tier,
            date_created=date_created,
            last_transaction_time=last_transaction_time,
            points_expire_in=points_expire_in,
            request_options=request_options,
        )
        return _response.data

    async def new_order(
        self,
        *,
        origin_request_id: str,
        timestamp: dt.datetime,
        id: typing.Optional[int] = OMIT,
        date_created: typing.Optional[dt.datetime] = OMIT,
        comment: typing.Optional[str] = OMIT,
        state: typing.Optional[GoodsOrderState] = OMIT,
        order_status: typing.Optional[GoodsOrderUpdateStatus] = OMIT,
        cash: typing.Optional[float] = OMIT,
        points: typing.Optional[float] = OMIT,
        total: typing.Optional[float] = OMIT,
        certificate_points: typing.Optional[float] = OMIT,
        customer: typing.Optional[CustomerShortInfo] = OMIT,
        delivery: typing.Optional[DeliveryType] = OMIT,
        online_payment: typing.Optional[OnlinePayment] = OMIT,
        payment_method: typing.Optional[PaymentMethod] = OMIT,
        items: typing.Optional[typing.Sequence[GoodsOrderItem]] = OMIT,
        purchase: typing.Optional[PurchaseCalc] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Parameters
        ----------
        origin_request_id : str
            Query identifier (UUID).

        timestamp : dt.datetime
            Timestamp in ISO8601 date format.

        id : typing.Optional[int]
            Order ID in the UDS.

        date_created : typing.Optional[dt.datetime]
            Order date.

        comment : typing.Optional[str]
            Comment on the order.

        state : typing.Optional[GoodsOrderState]
            Order status.

        order_status : typing.Optional[GoodsOrderUpdateStatus]
            Order processing status.

        cash : typing.Optional[float]
            Amount payable in currency units.

        points : typing.Optional[float]
            Number of deducted points.

        total : typing.Optional[float]
            Total order amount.

        certificate_points : typing.Optional[float]
            Number of deducted certificate points.

        customer : typing.Optional[CustomerShortInfo]

        delivery : typing.Optional[DeliveryType]

        online_payment : typing.Optional[OnlinePayment]

        payment_method : typing.Optional[PaymentMethod]

        items : typing.Optional[typing.Sequence[GoodsOrderItem]]
            Items information.

        purchase : typing.Optional[PurchaseCalc]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        import asyncio
        import datetime

        from fern import AsyncFernApi

        client = AsyncFernApi(
            signature="YOUR_SIGNATURE",
            username="YOUR_USERNAME",
            password="YOUR_PASSWORD",
        )


        async def main() -> None:
            await client.webhooks.new_order(
                origin_request_id="X-Origin-Request-Id",
                timestamp=datetime.datetime.fromisoformat(
                    "2024-01-15 09:30:00+00:00",
                ),
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.new_order(
            origin_request_id=origin_request_id,
            timestamp=timestamp,
            id=id,
            date_created=date_created,
            comment=comment,
            state=state,
            order_status=order_status,
            cash=cash,
            points=points,
            total=total,
            certificate_points=certificate_points,
            customer=customer,
            delivery=delivery,
            online_payment=online_payment,
            payment_method=payment_method,
            items=items,
            purchase=purchase,
            request_options=request_options,
        )
        return _response.data
