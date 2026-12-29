

import datetime as dt
import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .signal_delivery_failure_item_state import SignalDeliveryFailureItemState
from .signal_delivery_failure_item_status import SignalDeliveryFailureItemStatus


class SignalDeliveryFailureItem(UniversalBaseModel):
    agent_uid: str
    attempt_count: int
    binding_name: str
    can_retry: bool
    max_attempts: int
    outbound_key: str
    possible_duplicate: bool
    state: SignalDeliveryFailureItemState
    status: SignalDeliveryFailureItemStatus
    updated_at: dt.datetime

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
