

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .signal_binding_item_unaddressed_group_message_policy import SignalBindingItemUnaddressedGroupMessagePolicy
from .signal_binding_item_unmatched_sender_policy import SignalBindingItemUnmatchedSenderPolicy


class SignalBindingItem(UniversalBaseModel):
    adapter: str
    agent_uid: str
    config_key: str
    config_ref: str
    enabled: bool
    name: str
    unaddressed_group_message_policy: SignalBindingItemUnaddressedGroupMessagePolicy
    unavailable_reason: typing.Optional[str] = None
    unmatched_sender_policy: SignalBindingItemUnmatchedSenderPolicy

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
