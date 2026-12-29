

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .order_id import OrderId
from .order_status import OrderStatus
from .requirement_instance import RequirementInstance


class OrderStatusResponse(UniversalBaseModel):
    order_id: OrderId
    status: OrderStatus
    requirements: typing.List[RequirementInstance]

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
