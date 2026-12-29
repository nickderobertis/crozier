

import datetime as dt
import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .cancel_status_cancelled_orders_item import CancelStatusCancelledOrdersItem
from .cancel_status_order_events_item import CancelStatusOrderEventsItem
from .cancel_status_status import CancelStatusStatus


class CancelStatus(UniversalBaseModel):
    cancel_only: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="cancelOnly"),
        pydantic.Field(alias="cancelOnly", description='The symbol of the futures or "all" for cancelling all orders.'),
    ] = None
    """
    The symbol of the futures or "all" for cancelling all orders.
    """

    cancelled_orders: typing_extensions.Annotated[
        typing.Optional[typing.List[CancelStatusCancelledOrdersItem]],
        FieldMetadata(alias="cancelledOrders"),
        pydantic.Field(alias="cancelledOrders"),
    ] = None
    order_events: typing_extensions.Annotated[
        typing.Optional[typing.List[CancelStatusOrderEventsItem]],
        FieldMetadata(alias="orderEvents"),
        pydantic.Field(alias="orderEvents"),
    ] = None
    received_time: typing_extensions.Annotated[
        typing.Optional[dt.datetime],
        FieldMetadata(alias="receivedTime"),
        pydantic.Field(alias="receivedTime", description="The date and time the order cancellation was received."),
    ] = None
    """
    The date and time the order cancellation was received.
    """

    status: typing.Optional[CancelStatusStatus] = pydantic.Field(default=None)
    """
    The status of the order cancellation.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
