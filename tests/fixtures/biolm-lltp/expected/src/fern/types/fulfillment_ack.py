

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .order_id import OrderId
from .requirement_id import RequirementId
from .requirement_status import RequirementStatus
from .timestamp import Timestamp


class FulfillmentAck(UniversalBaseModel):
    order_id: OrderId
    requirement_id: RequirementId
    status: RequirementStatus
    acknowledged_at: typing.Optional[Timestamp] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
