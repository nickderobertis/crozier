

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .json_value import JsonValue
from .signal_binding_item import SignalBindingItem


class SignalBindingDetailResponse(UniversalBaseModel):
    config: typing.Optional[JsonValue] = None
    signal_binding: SignalBindingItem
    stored_secret_paths: typing.List[str]

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
