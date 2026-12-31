

import datetime as dt
import typing
from json.decoder import JSONDecodeError

from ..core.api_error import ApiError
from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.http_response import AsyncHttpResponse, HttpResponse
from ..core.parse_error import ParsingError
from ..core.request_options import RequestOptions
from ..core.serialization import convert_and_respect_annotation_metadata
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
from pydantic import ValidationError


OMIT = typing.cast(typing.Any, ...)


class RawWebhooksClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._client_wrapper = client_wrapper

    def transaction_created(
        self,
        *,
        origin_request_id: str,
        timestamp: dt.datetime,
        request: Operation,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[None]:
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
        HttpResponse[None]
        """
        _response = self._client_wrapper.httpx_client.request(
            "api/v2/events/operation",
            method="POST",
            json=convert_and_respect_annotation_metadata(object_=request, annotation=Operation, direction="write"),
            headers={
                "content-type": "application/json",
                "X-Origin-Request-Id": str(origin_request_id) if origin_request_id is not None else None,
                "X-Timestamp": str(timestamp) if timestamp is not None else None,
            },
            request_options=request_options,
            omit=OMIT,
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
    ) -> HttpResponse[None]:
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
        HttpResponse[None]
        """
        _response = self._client_wrapper.httpx_client.request(
            "api/v2/events/participant",
            method="POST",
            json={
                "id": id,
                "inviterId": inviter_id,
                "points": points,
                "discountRate": discount_rate,
                "cashbackRate": cashback_rate,
                "cashSpent": cash_spent,
                "savedFunds": saved_funds,
                "invitedCount": invited_count,
                "effectiveInvitedCount": effective_invited_count,
                "operationsCount": operations_count,
                "fullRefundsCount": full_refunds_count,
                "note": note,
                "membershipTier": convert_and_respect_annotation_metadata(
                    object_=membership_tier, annotation=MembershipTier, direction="write"
                ),
                "dateCreated": date_created,
                "lastTransactionTime": last_transaction_time,
                "pointsExpireIn": points_expire_in,
            },
            headers={
                "content-type": "application/json",
                "X-Origin-Request-Id": str(origin_request_id) if origin_request_id is not None else None,
                "X-Timestamp": str(timestamp) if timestamp is not None else None,
            },
            request_options=request_options,
            omit=OMIT,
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
    ) -> HttpResponse[None]:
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
        HttpResponse[None]
        """
        _response = self._client_wrapper.httpx_client.request(
            "api/v2/events/goods-order",
            method="POST",
            json={
                "id": id,
                "dateCreated": date_created,
                "comment": comment,
                "state": state,
                "orderStatus": order_status,
                "cash": cash,
                "points": points,
                "total": total,
                "certificatePoints": certificate_points,
                "customer": convert_and_respect_annotation_metadata(
                    object_=customer, annotation=CustomerShortInfo, direction="write"
                ),
                "delivery": convert_and_respect_annotation_metadata(
                    object_=delivery, annotation=DeliveryType, direction="write"
                ),
                "onlinePayment": convert_and_respect_annotation_metadata(
                    object_=online_payment, annotation=typing.Optional[OnlinePayment], direction="write"
                ),
                "paymentMethod": convert_and_respect_annotation_metadata(
                    object_=payment_method, annotation=PaymentMethod, direction="write"
                ),
                "items": convert_and_respect_annotation_metadata(
                    object_=items, annotation=typing.Sequence[GoodsOrderItem], direction="write"
                ),
                "purchase": convert_and_respect_annotation_metadata(
                    object_=purchase, annotation=PurchaseCalc, direction="write"
                ),
            },
            headers={
                "content-type": "application/json",
                "X-Origin-Request-Id": str(origin_request_id) if origin_request_id is not None else None,
                "X-Timestamp": str(timestamp) if timestamp is not None else None,
            },
            request_options=request_options,
            omit=OMIT,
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


class AsyncRawWebhooksClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._client_wrapper = client_wrapper

    async def transaction_created(
        self,
        *,
        origin_request_id: str,
        timestamp: dt.datetime,
        request: Operation,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[None]:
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
        AsyncHttpResponse[None]
        """
        _response = await self._client_wrapper.httpx_client.request(
            "api/v2/events/operation",
            method="POST",
            json=convert_and_respect_annotation_metadata(object_=request, annotation=Operation, direction="write"),
            headers={
                "content-type": "application/json",
                "X-Origin-Request-Id": str(origin_request_id) if origin_request_id is not None else None,
                "X-Timestamp": str(timestamp) if timestamp is not None else None,
            },
            request_options=request_options,
            omit=OMIT,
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
    ) -> AsyncHttpResponse[None]:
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
        AsyncHttpResponse[None]
        """
        _response = await self._client_wrapper.httpx_client.request(
            "api/v2/events/participant",
            method="POST",
            json={
                "id": id,
                "inviterId": inviter_id,
                "points": points,
                "discountRate": discount_rate,
                "cashbackRate": cashback_rate,
                "cashSpent": cash_spent,
                "savedFunds": saved_funds,
                "invitedCount": invited_count,
                "effectiveInvitedCount": effective_invited_count,
                "operationsCount": operations_count,
                "fullRefundsCount": full_refunds_count,
                "note": note,
                "membershipTier": convert_and_respect_annotation_metadata(
                    object_=membership_tier, annotation=MembershipTier, direction="write"
                ),
                "dateCreated": date_created,
                "lastTransactionTime": last_transaction_time,
                "pointsExpireIn": points_expire_in,
            },
            headers={
                "content-type": "application/json",
                "X-Origin-Request-Id": str(origin_request_id) if origin_request_id is not None else None,
                "X-Timestamp": str(timestamp) if timestamp is not None else None,
            },
            request_options=request_options,
            omit=OMIT,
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
    ) -> AsyncHttpResponse[None]:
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
        AsyncHttpResponse[None]
        """
        _response = await self._client_wrapper.httpx_client.request(
            "api/v2/events/goods-order",
            method="POST",
            json={
                "id": id,
                "dateCreated": date_created,
                "comment": comment,
                "state": state,
                "orderStatus": order_status,
                "cash": cash,
                "points": points,
                "total": total,
                "certificatePoints": certificate_points,
                "customer": convert_and_respect_annotation_metadata(
                    object_=customer, annotation=CustomerShortInfo, direction="write"
                ),
                "delivery": convert_and_respect_annotation_metadata(
                    object_=delivery, annotation=DeliveryType, direction="write"
                ),
                "onlinePayment": convert_and_respect_annotation_metadata(
                    object_=online_payment, annotation=typing.Optional[OnlinePayment], direction="write"
                ),
                "paymentMethod": convert_and_respect_annotation_metadata(
                    object_=payment_method, annotation=PaymentMethod, direction="write"
                ),
                "items": convert_and_respect_annotation_metadata(
                    object_=items, annotation=typing.Sequence[GoodsOrderItem], direction="write"
                ),
                "purchase": convert_and_respect_annotation_metadata(
                    object_=purchase, annotation=PurchaseCalc, direction="write"
                ),
            },
            headers={
                "content-type": "application/json",
                "X-Origin-Request-Id": str(origin_request_id) if origin_request_id is not None else None,
                "X-Timestamp": str(timestamp) if timestamp is not None else None,
            },
            request_options=request_options,
            omit=OMIT,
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
