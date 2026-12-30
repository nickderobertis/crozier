

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .order import Order
from .reject_event_reason import RejectEventReason


class RejectEvent(UniversalBaseModel):
    uid: typing.Optional[str] = pydantic.Field(default=None)
    """
    Unique id of order
    """

    order: typing.Optional[Order] = None
    reason: typing.Optional[RejectEventReason] = pydantic.Field(default=None)
    """
    The rejection reason for the order.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
