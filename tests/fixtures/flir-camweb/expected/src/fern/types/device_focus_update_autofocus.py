

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .device_focus_update_autofocus_autofocus import DeviceFocusUpdateAutofocusAutofocus


class DeviceFocusUpdateAutofocus(UniversalBaseModel):
    autofocus: typing.Optional[DeviceFocusUpdateAutofocusAutofocus] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
