

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .cancel_status_order_events_item_type import CancelStatusOrderEventsItemType
from .order import Order


class CancelStatusOrderEventsItem(UniversalBaseModel):
    type: typing.Optional[CancelStatusOrderEventsItemType] = pydantic.Field(default=None)
    """
    The type of the order event. Always "cancel".
    """

    uid: typing.Optional[str] = pydantic.Field(default=None)
    """
    The UID associated with the order.
    """

    order: typing.Optional[Order] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
