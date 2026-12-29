

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .localized_text import LocalizedText
from .signal_adapter_field import SignalAdapterField


class IdentityProviderAdapterItem(UniversalBaseModel):
    adapter_id: str
    capabilities: typing.List[str]
    default_provider_id: str
    display_name: typing.Optional[LocalizedText] = None
    fields: typing.List[SignalAdapterField]
    plugin_id: typing.Optional[str] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
