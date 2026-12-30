

import datetime as dt
import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .customer_short_info import CustomerShortInfo
from .delivery_type import DeliveryType
from .goods_order_item import GoodsOrderItem
from .goods_order_state import GoodsOrderState
from .goods_order_update_status import GoodsOrderUpdateStatus
from .online_payment import OnlinePayment
from .payment_method import PaymentMethod
from .purchase_calc import PurchaseCalc


class GoodsOrderDetailed(UniversalBaseModel):
    """
    Order information.
    """

    id: typing.Optional[int] = pydantic.Field(default=None)
    """
    Order ID in the UDS.
    """

    date_created: typing_extensions.Annotated[
        typing.Optional[dt.datetime],
        FieldMetadata(alias="dateCreated"),
        pydantic.Field(alias="dateCreated", description="Order date."),
    ] = None
    """
    Order date.
    """

    comment: typing.Optional[str] = pydantic.Field(default=None)
    """
    Comment on the order.
    """

    state: typing.Optional[GoodsOrderState] = pydantic.Field(default=None)
    """
    Order status.
    """

    order_status: typing_extensions.Annotated[
        typing.Optional[GoodsOrderUpdateStatus],
        FieldMetadata(alias="orderStatus"),
        pydantic.Field(alias="orderStatus", description="Order processing status."),
    ] = None
    """
    Order processing status.
    """

    cash: typing.Optional[float] = pydantic.Field(default=None)
    """
    Amount payable in currency units.
    """

    points: typing.Optional[float] = pydantic.Field(default=None)
    """
    Number of deducted points.
    """

    total: typing.Optional[float] = pydantic.Field(default=None)
    """
    Total order amount.
    """

    certificate_points: typing_extensions.Annotated[
        typing.Optional[float],
        FieldMetadata(alias="certificatePoints"),
        pydantic.Field(alias="certificatePoints", description="Number of deducted certificate points."),
    ] = None
    """
    Number of deducted certificate points.
    """

    customer: typing.Optional[CustomerShortInfo] = None
    delivery: typing.Optional[DeliveryType] = None
    online_payment: typing_extensions.Annotated[
        typing.Optional[OnlinePayment], FieldMetadata(alias="onlinePayment"), pydantic.Field(alias="onlinePayment")
    ] = None
    payment_method: typing_extensions.Annotated[
        typing.Optional[PaymentMethod], FieldMetadata(alias="paymentMethod"), pydantic.Field(alias="paymentMethod")
    ] = None
    items: typing.Optional[typing.List[GoodsOrderItem]] = pydantic.Field(default=None)
    """
    Items information.
    """

    purchase: typing.Optional[PurchaseCalc] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
