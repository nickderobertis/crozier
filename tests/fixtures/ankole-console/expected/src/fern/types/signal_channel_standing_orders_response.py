

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .signal_channel_standing_orders_item import SignalChannelStandingOrdersItem


class SignalChannelStandingOrdersResponse(UniversalBaseModel):
    standing_orders: SignalChannelStandingOrdersItem

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
