

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .localized_text import LocalizedText
from .signal_adapter_field import SignalAdapterField
from .signal_adapter_item_adapter_category import SignalAdapterItemAdapterCategory


class SignalAdapterItem(UniversalBaseModel):
    adapter_category: SignalAdapterItemAdapterCategory
    adapter_id: str
    display_name: typing.Optional[LocalizedText] = None
    fields: typing.List[SignalAdapterField]
    group_message_mode_field: SignalAdapterField
    plugin_id: typing.Optional[str] = None
    unmatched_sender_policy_field: SignalAdapterField

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
