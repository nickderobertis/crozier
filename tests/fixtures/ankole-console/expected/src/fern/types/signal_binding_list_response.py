

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .signal_binding_item import SignalBindingItem
from .signal_delivery_failure_item import SignalDeliveryFailureItem


class SignalBindingListResponse(UniversalBaseModel):
    delivery_failures: typing.List[SignalDeliveryFailureItem]
    signal_bindings: typing.List[SignalBindingItem]

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
