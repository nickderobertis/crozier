

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .order_id import OrderId
from .order_status import OrderStatus
from .timestamp import Timestamp


class CancelAck(UniversalBaseModel):
    order_id: OrderId
    status: OrderStatus
    cancelled_at: typing.Optional[Timestamp] = None
    reason: typing.Optional[str] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
