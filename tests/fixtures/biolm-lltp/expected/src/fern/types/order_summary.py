

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .order_id import OrderId
from .order_status import OrderStatus
from .requirement_instance import RequirementInstance
from .service_id import ServiceId
from .timestamp import Timestamp


class OrderSummary(UniversalBaseModel):
    order_id: OrderId
    service_id: ServiceId
    status: OrderStatus
    requirements: typing.List[RequirementInstance]
    created_at: typing.Optional[Timestamp] = None
    updated_at: typing.Optional[Timestamp] = None
    metadata: typing.Optional[typing.Dict[str, typing.Any]] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
